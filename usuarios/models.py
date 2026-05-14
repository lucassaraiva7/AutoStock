from django.db import models

from django.contrib.auth.models import AbstractUser
from django.db import models

class Usuario(AbstractUser):
    # Definição do Enum (tipo: admin, pet) conforme o diagrama de classe
    ADMIN = 'admin'
    PET = 'pet'
    
    TIPO_CHOICES = [
        (ADMIN, 'Administrador'),
        (PET, 'Membro PET'),
    ]
    
    tipo = models.CharField(
        max_length=10,
        choices=TIPO_CHOICES,
        default=PET
    )

    def __str__(self):
        return self.username
