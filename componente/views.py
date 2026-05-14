from django.urls import reverse_lazy
from django.views.generic import ListView, CreateView
from django.db.models import Q  # Importante para fazer a busca em múltiplos campos (OU)
from .models import Componente
from .forms import ComponenteForm
from categoria.models import Categoria  # Importamos para listar no select de filtros
from django.views.generic import UpdateView 

class ComponenteListView(ListView):
    model = Componente
    template_name = 'componente/componente_list.html'
    context_object_name = 'componentes'

    def get_queryset(self):
        """
        Este método filtra os componentes no banco de dados com base
        nos parâmetros que vêm da URL.
        """
        queryset = super().get_queryset()
        
        # Captura os valores enviados pelo formulário (via método GET)
        busca = self.request.GET.get('q')
        categoria_id = self.request.GET.get('categoria')

        # Se o usuário digitou algo na busca
        if busca:
            queryset = queryset.filter(
                Q(nome__icontains=busca) | Q(descricao__icontains=busca)
            )
        
        # Se o usuário selecionou uma categoria específica
        if categoria_id:
            queryset = queryset.filter(categoria_id=categoria_id)
            
        return queryset

    def get_context_data(self, **kwargs):
        """
        Este método adiciona informações extras ao template.
        Aqui, estamos enviando a lista de todas as categorias para o dropdown.
        """
        context = super().get_context_data(**kwargs)
        context['categorias'] = Categoria.objects.all()
        return context

class ComponenteCreateView(CreateView):
    model = Componente
    form_class = ComponenteForm
    template_name = 'componente/componente_form.html'
    success_url = reverse_lazy('componente_list')
    

class ComponenteUpdateView(UpdateView):
    model = Componente
    form_class = ComponenteForm
    template_name = 'componente/componente_form.html' # Usa o mesmo form do cadastro!
    success_url = reverse_lazy('componente_list')