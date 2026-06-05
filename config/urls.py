from django.contrib import admin
from django.urls import path, include
from config import settings
from django.conf.urls.static import static 
from emprestimo.views import DashboardHomeView

urlpatterns = [
    path('admin/', admin.site.urls), 
    
    path('componentes/', include('componente.urls')),
    path('', DashboardHomeView.as_view(), name='dashboard_home'),
    path('emprestimos/', include('emprestimo.urls')),
] + static(settings.MEDIA_URL, document_root=settings.MEDIA_ROOT)