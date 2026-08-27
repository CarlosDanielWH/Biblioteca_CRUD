from django.shortcuts import render

from biblioteca.forms import EditorForm
from django.core.urlresolvers import reverse_lazy
from biblioteca.models import Editor

from django.views.generic import CreateView, UpdateView, ListView, DeleteView

class EditorList(ListView):
    model = Editor
    template_name = 'editores/lista_editores.html'
    context_object_name = 'editores'

    def get_context_data(self, **kwargs):
        context = super(EditorList, self).get_context_data(**kwargs)
        context['crear_url'] = 'biblioteca:editor_crear'
        context['editar_url'] = 'biblioteca:editor_editar'
        context['eliminar_url'] = 'biblioteca:editor_borrar'
        context['vista_type'] = 'Clases'
        return context

class EditorCreate(CreateView):
    model = Editor
    form_class = EditorForm
    template_name = 'editores/formulario_editores.html'
    success_url = reverse_lazy('biblioteca:editor_listar')

    def get_context_data(self, **kwargs):
            context = super(EditorCreate, self).get_context_data(**kwargs)
            context['cancelar_button'] = 'biblioteca:editor_listar'
            context['vista_type'] = 'Clases'
            return context

class EditorUpdate(UpdateView):
    model = Editor
    form_class = EditorForm
    template_name = 'editores/formulario_editores.html'
    success_url = reverse_lazy('biblioteca:editor_listar')

    def get_context_data(self, **kwargs):
            context = super(EditorUpdate, self).get_context_data(**kwargs)
            context['cancelar_button'] = 'biblioteca:editor_listar'
            context['vista_type'] = 'Clases'
            return context

class EditorDelete(DeleteView):
    model = Editor
    template_name = 'editores/editor_delete.html'
    success_url = reverse_lazy('biblioteca:editor_listar')

    def get_context_data(self, **kwargs):
            context = super(EditorDelete, self).get_context_data(**kwargs)
            context['cancelar_button'] = 'biblioteca:editor_listar'
            context['vista_type'] = 'Clases'
            return context
