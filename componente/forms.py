from django import forms
from .models import Componente

class ComponenteForm(forms.ModelForm):
    class Meta:
        model = Componente
        # Campos exigidos pelo diagrama
        fields = ['nome', 'categoria', 'descricao', 'quantidade', 'estoque_minimo', 'imagem']
        
        # Adicionando classes CSS para ficar bonito (ex: Bootstrap)
        widgets = {
            'nome': forms.TextInput(attrs={'class': 'form-control'}),
            'categoria': forms.Select(attrs={'class': 'form-select'}),
            'descricao': forms.Textarea(attrs={'class': 'form-control', 'rows': 3}),
            'quantidade': forms.NumberInput(attrs={'class': 'form-control'}),
            'estoque_minimo': forms.NumberInput(attrs={'class': 'form-control'}),
            'imagem': forms.FileInput(attrs={'class': 'form-control'}),
        }