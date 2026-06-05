from django.db import models
from componente.models import Componente
from datetime import date

class Emprestimo(models.Model):
    nome_solicitante = models.CharField(max_length=100)
    telefone_solicitante = models.CharField(max_length=20)
    data_emprestimo = models.DateTimeField(auto_now_add=True)
    data_devolucao_prevista = models.DateField() 
    data_devolucao = models.DateTimeField(null=True, blank=True)
    ativo = models.BooleanField(default=True)

    def __str__(self):
        return f"Empréstimo de {self.nome_solicitante}"

    @property
    def esta_atrasado(self):
        if self.ativo and self.data_devolucao_prevista < date.today():
            return True
        return False

# Faltava esse modelo aqui embaixo:
class ItemEmprestimo(models.Model):
    emprestimo = models.ForeignKey(Emprestimo, on_delete=models.CASCADE, related_name='itens')
    componente = models.ForeignKey(Componente, on_delete=models.CASCADE)
    quantidade = models.PositiveIntegerField()

    def __str__(self):
        return f"{self.quantidade}x {self.componente.nome}"