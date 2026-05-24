from django.db import models
from django.contrib.auth.models import User

# Modelo 1: Perfil de usuario.
class Perfil(models.Model):
    user = models.OneToOneField(User, on_delete=models.CASCADE)
    bio = models.TextField(max_length=500, blank=True)
    location = models.CharField(max_length=100, blank=True)
    birth_date = models.DateField(null=True, blank=True)
    def __str__(self):
        return self.user.username
    
# Modelo 2: Mensajes.
class Mensaje(models.Model):
    emisor = models.ForeignKey(User, on_delete=models.CASCADE, related_name='mensajes_enviados')
    receptor = models.ForeignKey(User, on_delete=models.CASCADE, related_name='mensajes_recibidos')
    contenido = models.TextField()
    fecha_envio = models.DateTimeField(auto_now_add=True)
    def __str__(self):
        return f'Mensaje de {self.emisor.username} a {self.receptor.username}'


# Modelo 3: suscripciones.
class Suscripcion(models.Model):
    usuario = models.ForeignKey(User, on_delete=models.CASCADE, related_name='suscripciones')
    fecha_suscripcion = models.DateTimeField(auto_now_add=True)
    def __str__(self):
        return f'Suscripción de {self.usuario.username}'