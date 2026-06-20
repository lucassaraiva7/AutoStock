from django.urls import path
from .views import EmprestimoDashboardView, DevolucaoView, GerarRelatorioView

urlpatterns = [
    path('', EmprestimoDashboardView.as_view(), name='emprestimo_dashboard'),
    path('<int:pk>/devolucao/', DevolucaoView.as_view(), name='devolucao'),

    path('relatorios/', GerarRelatorioView.as_view(), name='gerar_relatorio'),
]