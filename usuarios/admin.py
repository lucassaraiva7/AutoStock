from django.contrib import admin
from django.contrib.auth.admin import UserAdmin
from .models import Usuario

class CustomUserAdmin(UserAdmin):
    # Adiciona a coluna 'tipo' na lista de usuários (o que você vê no print)
    list_display = ('username', 'email', 'tipo', 'is_staff')
    
    # Garante que o campo 'tipo' apareça na hora de editar o usuário
    fieldsets = UserAdmin.fieldsets + (
        ('Cargo/Função', {'fields': ('tipo',)}),
    )

admin.site.register(Usuario, CustomUserAdmin)