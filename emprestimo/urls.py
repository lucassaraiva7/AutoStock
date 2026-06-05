from django.urls import path
from .views import EmprestimoDashboardView, DevolucaoView

urlpatterns = [
    path('', EmprestimoDashboardView.as_view(), name='emprestimo_dashboard'),
    path('<int:pk>/devolucao/', DevolucaoView.as_view(), name='devolucao'),
]