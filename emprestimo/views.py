from django.shortcuts import render, redirect, get_object_or_404
from django.views import View
from django.views.generic import TemplateView # Novo: Para a página inicial
from django.contrib import messages
from django.utils import timezone
from django.db.models import F # Novo: Para comparar a quantidade atual com o estoque mínimo
from datetime import date # Novo: Para calcular os atrasos de devolução
from django.contrib.auth.mixins import LoginRequiredMixin

import emprestimo # NOVO: Import para trancar as views

from .models import Emprestimo, ItemEmprestimo
from componente.models import Componente

class DashboardHomeView(LoginRequiredMixin, TemplateView):
    template_name = 'emprestimo/dashboard_home.html'

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        today = date.today()

        # 1. Métricas Globais do Estoque
        context['total_componentes'] = Componente.objects.count()
        context['itens_esgotados'] = Componente.objects.filter(quantidade=0).count()
        context['baixo_estoque'] = Componente.objects.filter(
            quantidade__gt=0, 
            quantidade__lte=F('estoque_minimo')
        ).count()

        # 2. Métricas Globais de Empréstimos
        context['emprestimos_ativos'] = Emprestimo.objects.filter(ativo=True).count()
        context['emprestimos_atrasados'] = Emprestimo.objects.filter(
            ativo=True, 
            data_devolucao_prevista__lt=today
        ).count()

        # 3. Listas Rápidas para os painéis da Home (Máximo 5 itens)
        context['ultimos_emprestimos'] = Emprestimo.objects.filter(ativo=True).order_by('-data_emprestimo')[:5]
        context['alertas_estoque'] = Componente.objects.filter(quantidade__lte=F('estoque_minimo')).order_by('quantidade')[:5]

        return context


class EmprestimoDashboardView(LoginRequiredMixin, View):
    def get(self, request):
        # Empréstimos que ainda não foram devolvidos
        emprestimos_ativos = Emprestimo.objects.filter(ativo=True).prefetch_related('itens__componente')
        
        # Histórico de empréstimos já devolvidos
        historico_emprestimos = Emprestimo.objects.filter(ativo=False).prefetch_related('itens__componente').order_by('-data_devolucao')
        
        # Componentes que possuem estoque disponível
        componentes = Componente.objects.filter(quantidade__gt=0)
        
        return render(request, 'emprestimo/dashboard.html', {
            'emprestimos_ativos': emprestimos_ativos,
            'historico_emprestimos': historico_emprestimos,
            'componentes': componentes
        })

    def post(self, request):
        nome = request.POST.get('nome')
        telefone = request.POST.get('telefone')
        data_prevista = request.POST.get('data_devolucao_prevista')
        
        componente_ids = request.POST.getlist('componentes[]')
        quantidades = request.POST.getlist('quantidades[]')
        
        if not nome or not telefone or not data_prevista or not componente_ids:
            messages.error(request, "Preencha todos os campos e adicione pelo menos um componente.")
            return redirect('emprestimo_dashboard')
            
        # Cria a ficha do empréstimo com a data prevista
        emprestimo = Emprestimo.objects.create(
            nome_solicitante=nome,
            telefone_solicitante=telefone,
            data_devolucao_prevista=data_prevista
        )
        
        # Vincula os componentes e atualiza o estoque
        for comp_id, qtd_str in zip(componente_ids, quantidades):
            qtd = int(qtd_str)
            componente = get_object_or_404(Componente, id=comp_id)
            
            if componente.quantidade >= qtd:
                ItemEmprestimo.objects.create(
                    emprestimo=emprestimo,
                    componente=componente,
                    quantidade=qtd
                )
                # DÁ BAIXA NO ESTOQUE
                componente.quantidade -= qtd
                componente.save()
            else:
                messages.error(request, f"Estoque insuficiente para o item: {componente.nome}. Saldo atual: {componente.quantidade}")
                emprestimo.delete()
                return redirect('emprestimo_dashboard')
                
        messages.success(request, "Empréstimo realizado com sucesso e estoque atualizado!")
        return redirect('emprestimo_dashboard')


class DevolucaoView(LoginRequiredMixin, View):
    def post(self, request, pk):
        get_object_or_404(Emprestimo, pk=pk, ativo=True)
        
        # DEVOLVE OS ITENS AO ESTOQUE
        for item in emprestimo.itens.all():
            componente = item.componente
            componente.quantidade += item.quantidade
            componente.save()
            
        # Atualiza a situação do empréstimo
        emprestimo.ativo = False
        emprestimo.data_devolucao = timezone.now()
        emprestimo.save()
        
        messages.success(request, f"Devolução de {emprestimo.nome_solicitante} processada! Itens retornaram ao estoque.")
        return redirect('emprestimo_dashboard')