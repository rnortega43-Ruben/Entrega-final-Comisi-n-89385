from django.contrib import admin
from django.urls import path, include # Importar include para incluir las URLs de la aplicación usuarios

from django.urls import path
from .views import (
    MensajeListView, MensajeDetailView, 
    MensajeCreateView, MensajeUpdateView, MensajeDeleteView
)

urlpatterns = [
    path('', MensajeListView.as_view(), name='admin'),
    path('mensajes/', MensajeListView.as_view(), name='mensaje_listar'),
    path('mensajes/<int:pk>/', MensajeDetailView.as_view(), name='mensaje_detalle'),
    path('mensajes/nuevo/', MensajeCreateView.as_view(), name='mensaje_crear'),
    path('mensajes/<int:pk>/editar/', MensajeUpdateView.as_view(), name='mensaje_editar'),
    path('mensajes/<int:pk>/borrar/', MensajeDeleteView.as_view(), name='mensaje_borrar'),
   
]