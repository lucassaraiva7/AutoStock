from django.urls import path
from .views import ComponenteListView, ComponenteCreateView, ComponenteUpdateView

urlpatterns = [
    path('', ComponenteListView.as_view(), name='componente_list'),
    path('novo/', ComponenteCreateView.as_view(), name='componente_create'),
    path('<int:pk>/editar/', ComponenteUpdateView.as_view(), name='componente_update'),
]