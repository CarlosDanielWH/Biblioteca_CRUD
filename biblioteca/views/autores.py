from django.shortcuts import render

from biblioteca.forms import AutorForm
from django.core.urlresolvers import reverse_lazy
from biblioteca.models import Autor

from django.views.generic import CreateView, UpdateView, ListView, DeleteView

class AutorList(ListView):
    model = Autor
    template_name = 'autores/lista_autores.html'
    context_object_name= 'autores'

    def get_context_data(self, **kwargs):
        context = super(AutorList, self).get_context_data(**kwargs)
        context['crear_url'] = 'biblioteca:autor_crear'
        context['editar_url'] = 'biblioteca:autor_editar'
        context['eliminar_url'] = 'biblioteca:autor_borrar'
        context['vista_type'] = 'Clases'
        return context

class AutorCreate(CreateView):
    model = Autor
    form_class = AutorForm
    template_name = 'autores/formulario_autor.html'
    success_url = reverse_lazy('biblioteca:autor_listar')

    def get_context_data(self, **kwargs):
        context = super(AutorCreate, self).get_context_data(**kwargs)
        context['cancelar_button'] = 'biblioteca:autor_listar'
        context['vista_type'] = 'Clases'
        return context

class AutorUpdate(UpdateView):
    model = Autor
    form_class = AutorForm
    template_name = 'autores/formulario_autor.html'
    success_url = reverse_lazy('biblioteca:autor_listar')

    def get_context_data(self, **kwargs):
        context = super(AutorUpdate, self).get_context_data(**kwargs)
        context['cancelar_button'] = 'biblioteca:autor_listar'
        context['vista_type'] = 'Clases'
        return context

class AutorDelete(DeleteView):
    model = Autor
    template_name = 'autores/autor_delete.html'
    success_url = reverse_lazy('biblioteca:autor_listar')

    def get_context_data(self, **kwargs):
        context = super(AutorDelete, self).get_context_data(**kwargs)
        context['cancelar_button'] = 'biblioteca:autor_listar'
        context['vista_type'] = 'Clases'
        return context

