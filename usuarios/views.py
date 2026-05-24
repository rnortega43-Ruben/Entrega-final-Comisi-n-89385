from django.urls import reverse_lazy
from django.views.generic import ListView, DetailView, CreateView, UpdateView, DeleteView
from .models import Mensaje

## LEER (ListView)
class MensajeListView(ListView):
    model = Mensaje
    template_name = 'usuarios/mensaje_list.html'
    context_object_name = 'mensajes'

class MensajeDetailView(DetailView):
    model = Mensaje
    template_name = 'usuarios/mensaje_detail.html'

# CREAR (CreateView)
class MensajeCreateView(CreateView):
    model = Mensaje
    template_name = 'usuarios/mensaje_form.html'
    fields = ['emisor', 'receptor', 'contenido']
    success_url = reverse_lazy('mensaje_listar')

# ACTUALIZAR (UpdateView)
class MensajeUpdateView(UpdateView):
    model = Mensaje
    template_name = 'usuarios/mensaje_form.html'
    fields = ['emisor', 'receptor', 'contenido']
    success_url = reverse_lazy('mensaje_listar')

# ELIMINAR (DeleteView)
class MensajeDeleteView(DeleteView):
    model = Mensaje
    template_name = 'usuarios/mensaje_confirm_delete.html'
    success_url = reverse_lazy('mensaje_listar')

