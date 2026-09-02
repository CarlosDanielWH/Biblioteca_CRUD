from django.shortcuts import render

from biblioteca.forms import AutorForm
from django.core.urlresolvers import reverse, reverse_lazy
from biblioteca.models import Autor

from django.views.generic import CreateView, UpdateView, ListView, DeleteView

from django.contrib import messages
from django.utils.html import format_html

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

    def form_valid(self, form):
                self.object = form.save()
                
                messages.success(
                    self.request, 
                    "El autor " + format_html(
                        '<a href="{}">{}</a>', 
                        reverse(
                            'biblioteca:autor_editar', 
                            kwargs={
                                'pk': self.object.pk}
                                ),
                                self.object.nombre
                                ) + " ha sido creado exitosamente.")
        
                return super(AutorCreate, self).form_valid(form)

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

    def form_valid(self, form):
                self.object = form.save()
                
                messages.success(
                    self.request, 
                    "El autor " + format_html(
                        '<a href="{}">{}</a>', 
                        reverse(
                            'biblioteca:autor_editar', 
                            kwargs={
                                'pk': self.object.pk}
                                ),
                                self.object.nombre
                                ) + " ha sido actualizado exitosamente.")
        
                return super(AutorUpdate, self).form_valid(form)

class AutorDelete(DeleteView):
    model = Autor
    template_name = 'autores/autor_delete.html'
    success_url = reverse_lazy('biblioteca:autor_listar')

    def get_context_data(self, **kwargs):
        context = super(AutorDelete, self).get_context_data(**kwargs)
        context['cancelar_button'] = 'biblioteca:autor_listar'
        context['vista_type'] = 'Clases'
        return context

    def delete(self, request, *args, **kwargs):
            response = super(AutorDelete, self).delete(
                request, *args, **kwargs
            )
    
            messages.success(
                request,
                'El autor fue eliminado exitosamente.'
            )
    
            return response
