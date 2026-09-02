from django.shortcuts import render

from biblioteca.forms import EditorForm
from django.core.urlresolvers import reverse_lazy, reverse
from biblioteca.models import Editor

from django.contrib import messages
from django.utils.html import format_html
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

    def form_valid(self, form):
            self.object = form.save()
            
            messages.success(
                self.request, 
                "El editor " + format_html(
                    '<a href="{}">{}</a>', 
                    reverse(
                        'biblioteca:editor_editar', 
                        kwargs={
                            'pk': self.object.pk}
                            ),
                            self.object.nombre
                            ) + " ha sido creado exitosamente.")
    
            return super(EditorCreate, self).form_valid(form)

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

    def form_valid(self, form):
                self.object = form.save()
                
                messages.success(
                    self.request, 
                    "El editor " + format_html(
                        '<a href="{}">{}</a>', 
                        reverse(
                            'biblioteca:editor_editar', 
                            kwargs={
                                'pk': self.object.pk}
                                ),
                                self.object.nombre
                                ) + " ha sido actualizado exitosamente.")
        
                return super(EditorUpdate, self).form_valid(form)

class EditorDelete(DeleteView):
    model = Editor
    template_name = 'editores/editor_delete.html'
    success_url = reverse_lazy('biblioteca:editor_listar')

    def get_context_data(self, **kwargs):
            context = super(EditorDelete, self).get_context_data(**kwargs)
            context['cancelar_button'] = 'biblioteca:editor_listar'
            context['vista_type'] = 'Clases'
            return context

    def delete(self, request, *args, **kwargs):
            response = super(EditorDelete, self).delete(
                request, *args, **kwargs
            )
    
            messages.success(
                request,
                'El editor fue eliminado exitosamente.'
            )
    
            return response