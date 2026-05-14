from django.urls import path
from .views import ComponenteListView, ComponenteCreateView

urlpatterns = [
    path('', ComponenteListView.as_view(), name='componente_list'),
    path('novo/', ComponenteCreateView.as_view(), name='componente_create'),
]