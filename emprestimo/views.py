from django.shortcuts import render, redirect, get_object_or_404
from django.views import View
from django.views.generic import TemplateView
from django.contrib import messages
from django.utils import timezone
from django.db.models import F, Count
from django.template.loader import render_to_string
from django.http import HttpResponse
from django.contrib.auth.mixins import LoginRequiredMixin
from datetime import date
from xhtml2pdf import pisa 

# Seus models
from .models import Emprestimo, ItemEmprestimo
from componente.models import Componente

class DashboardHomeView(LoginRequiredMixin, TemplateView):
    template_name = 'emprestimo/dashboard_home.html'

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        today = date.today()
        context['total_componentes'] = Componente.objects.count()
        context['itens_esgotados'] = Componente.objects.filter(quantidade=0).count()
        context['baixo_estoque'] = Componente.objects.filter(quantidade__gt=0, quantidade__lte=F('estoque_minimo')).count()
        context['emprestimos_ativos'] = Emprestimo.objects.filter(ativo=True).count()
        context['emprestimos_atrasados'] = Emprestimo.objects.filter(ativo=True, data_devolucao_prevista__lt=today).count()
        context['ultimos_emprestimos'] = Emprestimo.objects.filter(ativo=True).order_by('-data_emprestimo')[:5]
        context['alertas_estoque'] = Componente.objects.filter(quantidade__lte=F('estoque_minimo')).order_by('quantidade')[:5]
        return context

class EmprestimoDashboardView(LoginRequiredMixin, View):
    def get(self, request):
        emprestimos_ativos = Emprestimo.objects.filter(ativo=True).prefetch_related('itens__componente')
        historico_emprestimos = Emprestimo.objects.filter(ativo=False).prefetch_related('itens__componente').order_by('-data_devolucao')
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
            messages.error(request, "Preencha todos os campos.")
            return redirect('emprestimo_dashboard')
            
        emprestimo = Emprestimo.objects.create(nome_solicitante=nome, telefone_solicitante=telefone, data_devolucao_prevista=data_prevista)
        
        for comp_id, qtd_str in zip(componente_ids, quantidades):
            qtd = int(qtd_str)
            componente = get_object_or_404(Componente, id=comp_id)
            if componente.quantidade >= qtd:
                ItemEmprestimo.objects.create(emprestimo=emprestimo, componente=componente, quantidade=qtd)
                componente.quantidade -= qtd
                componente.save()
            else:
                emprestimo.delete()
                return redirect('emprestimo_dashboard')
        return redirect('emprestimo_dashboard')

class DevolucaoView(LoginRequiredMixin, View):
    def post(self, request, pk):
        emprestimo = get_object_or_404(Emprestimo, pk=pk, ativo=True) # CORRIGIDO: Atribuído à variável
        for item in emprestimo.itens.all():
            componente = item.componente
            componente.quantidade += item.quantidade
            componente.save()
        emprestimo.ativo = False
        emprestimo.data_devolucao = timezone.now()
        emprestimo.save()
        return redirect('emprestimo_dashboard')

class GerarRelatorioView(LoginRequiredMixin, View):
    def get(self, request):
        return render(request, 'emprestimo/relatorio_form.html')

    def post(self, request):
        data_inicio = request.POST.get('data_inicio')
        data_fim = request.POST.get('data_fim')
        today = date.today()

        # 1. KPIs de Resumo
        total_estoque = Componente.objects.count()
        ativos_count = Emprestimo.objects.filter(ativo=True, data_emprestimo__range=[data_inicio, data_fim]).count()
        atrasados_count = Emprestimo.objects.filter(ativo=True, data_devolucao_prevista__lt=today).count()
        criticos_count = Componente.objects.filter(quantidade__lte=F('estoque_minimo')).count()

        # 2. Componentes mais emprestados (Top 5)
        mais_emprestados = ItemEmprestimo.objects.filter(
            emprestimo__data_emprestimo__range=[data_inicio, data_fim]
        ).values('componente__nome').annotate(total=Count('componente')).order_by('-total')[:5]

        # Cálculo de porcentagem para o gráfico de barras dos mais emprestados
        max_componentes = max([item['total'] for item in mais_emprestados], default=1)
        for item in mais_emprestados:
            item['porcentagem'] = int((item['total'] / max_componentes) * 100)

        # 3. Tabela Principal: Histórico de Empréstimos do Período
        lista_emprestimos = Emprestimo.objects.filter(
            data_emprestimo__range=[data_inicio, data_fim]
        ).order_by('-data_emprestimo')

        # 4. Tabela de Estoque Crítico
        itens_criticos = Componente.objects.filter(quantidade__lte=F('estoque_minimo')).order_by('quantidade')

        # Renderização do template
        html_string = render_to_string('emprestimo/pdf_template.html', {
            'inicio': data_inicio,
            'fim': data_fim,
            'data_geracao': today,
            'total_estoque': total_estoque,
            'ativos_count': ativos_count,
            'atrasados_count': atrasados_count,
            'criticos_count': criticos_count,
            'mais_emprestados': mais_emprestados,
            'lista_emprestimos': lista_emprestimos,
            'itens_criticos': itens_criticos,
        })

        response = HttpResponse(content_type='application/pdf')
        response['Content-Disposition'] = f'attachment; filename="Relatorio_Almoxarifado_{data_inicio}.pdf"'

        pisa_status = pisa.CreatePDF(html_string, dest=response)
        return response