from django.contrib import admin
from django.urls import path, include
from config import settings
from django.conf.urls.static import static 
from django.contrib.auth import views as auth_views # Novo import para gerenciar a sessão
from emprestimo.views import DashboardHomeView

urlpatterns = [
    path('admin/', admin.site.urls), 
    
    path('componentes/', include('componente.urls')),
    path('', DashboardHomeView.as_view(), name='dashboard_home'),
    path('emprestimos/', include('emprestimo.urls')),
    
    # Adicionando as rotas de autenticação do AutoStock
    path('login/', auth_views.LoginView.as_view(template_name='registration/login.html'), name='login'),
    path('logout/', auth_views.LogoutView.as_view(), name='logout'),
    
] + static(settings.MEDIA_URL, document_root=settings.MEDIA_ROOT)