from django.db import models
from categoria.models import Categoria
from django.core.validators import MinValueValidator # Importe o validador!

class Componente(models.Model):
    categoria = models.ForeignKey(
        Categoria, 
        on_delete=models.PROTECT, 
        related_name='componentes'
    )
    
    nome = models.CharField(max_length=100)
    descricao = models.TextField(blank=True)
    imagem = models.ImageField(upload_to='componentes/', blank=True, null=True)
    
    # Adicionamos o MinValueValidator com a sua mensagem personalizada
    quantidade = models.IntegerField(
        default=0,
        validators=[MinValueValidator(0, message="Este componente não aceita valor negativo.")]
    )
    
    estoque_minimo = models.IntegerField(
        default=0,
        validators=[MinValueValidator(0, message="Insira um valor válido para o estoque mínimo.")]
    )

    def __str__(self):
        return self.nome

    @property
    def precisa_repor(self):
        return self.quantidade <= self.estoque_minimo