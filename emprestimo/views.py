from django.shortcuts import render, redirect, get_object_or_404
from django.views import View
from django.contrib import messages
from django.utils import timezone
from .models import Emprestimo, ItemEmprestimo
from componente.models import Componente

class EmprestimoDashboardView(View):
    def get(self, request):
        # Empréstimos que ainda não foram devolvidos
        emprestimos_ativos = Emprestimo.objects.filter(ativo=True).prefetch_related('itens__componente')
        
        # NOVA LINHA: Histórico de empréstimos já devolvidos
        historico_emprestimos = Emprestimo.objects.filter(ativo=False).prefetch_related('itens__componente').order_by('-data_devolucao')
        
        # Componentes que possuem estoque disponível
        componentes = Componente.objects.filter(quantidade__gt=0)
        
        return render(request, 'emprestimo/dashboard.html', {
            'emprestimos_ativos': emprestimos_ativos,
            'historico_emprestimos': historico_emprestimos, # Enviando para o HTML
            'componentes': componentes
        })

    def post(self, request):
        nome = request.POST.get('nome')
        telefone = request.POST.get('telefone')
        
        # NOVA LINHA: Captura a data preenchida no input
        data_prevista = request.POST.get('data_devolucao_prevista')
        
        componente_ids = request.POST.getlist('componentes[]')
        quantidades = request.POST.getlist('quantidades[]')
        
        # Atualize a validação para incluir a data_prevista
        if not nome or not telefone or not data_prevista or not componente_ids:
            messages.error(request, "Preencha todos os campos e adicione pelo menos um componente.")
            return redirect('emprestimo_dashboard')
            
        # Salva incluindo a nova data
        emprestimo = Emprestimo.objects.create(
            nome_solicitante=nome,
            telefone_solicitante=telefone,
            data_devolucao_prevista=data_prevista # Linha atualizada
        )
        
        # 2. Vincula os componentes e atualiza o estoque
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
                emprestimo.delete() # Cancela o empréstimo inteiro caso falte um item
                return redirect('emprestimo_dashboard')
                
        messages.success(request, "Empréstimo realizado com sucesso e estoque atualizado!")
        return redirect('emprestimo_dashboard')

class DevolucaoView(View):
    def post(self, request, pk):
        emprestimo = get_object_or_404(Emprestimo, pk=pk, ativo=True)
        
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