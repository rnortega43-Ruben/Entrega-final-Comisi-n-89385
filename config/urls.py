from django.contrib import admin
from django.urls import path, include # Agregá 'include'

urlpatterns = [
    path('admin/', admin.site.register),
    path('', include('usuarios.urls')), # Conecta las URLs de la app
]