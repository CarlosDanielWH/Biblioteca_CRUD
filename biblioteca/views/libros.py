from django.shortcuts import render
from django.core.urlresolvers import reverse, reverse_lazy
from django.views.generic import ListView, CreateView, UpdateView, DeleteView, DetailView

from biblioteca.forms import LibroForm
from biblioteca.models import Libro

from django.contrib import messages
from django.utils.html import format_html

def formulario_buscar(request):
    return render(request,'formulario_buscar.html')
#def buscar(request):
#    if 'q' in request.GET and request.GET['q']:
#       q = request.GET['q']
#        libros = Libro.objects.filter(titulo__icontains=q)
#        return render(request,'resultados.html', {'libros':libros, 'query':q})
#    else:
#        return render(request, 'formulario_buscar.html', {'error':True})

def buscar(request):
    errors=[]
    if 'q' in request.GET:
        q=request.GET['q']
        if not q:
            errors.append('Introduzca un termino de busqueda')
        elif len(q) > 20:
            errors.append('Introduzca un termino de busqueda menor a 20 caracteres')
        else:
            libros=Libro.objects.filter(titulo__icontains=q)
            return render(request, 'resultados.html', {'libros':libros, 'query':q})
    return render(request,'home.html',{'errors':errors})



class LibrosList(ListView):
    model= Libro
    template_name = 'libros/lista_libros.html'
    context_object_name = 'libros'

    def get_context_data(self, **kwargs):
        context = super(LibrosList, self).get_context_data(**kwargs)
        context['crear_url'] = 'biblioteca:libro_crear'
        context['editar_url'] = 'biblioteca:libro_editar'
        context['eliminar_url'] = 'biblioteca:libro_borrar'
        context['vista_type'] = 'Clases'
        return context



class LibrosCreate(CreateView):
    model = Libro
    form_class = LibroForm
    template_name = 'libros/formulario_libros.html'
    success_url = reverse_lazy('biblioteca:libro_listar')

    def get_context_data(self, **kwargs):
        context = super(LibrosCreate, self).get_context_data(**kwargs)
        context['vista_type'] = 'Clases'
        context['cancelar_button'] = 'biblioteca:libro_listar'
        return context

    def form_valid(self, form):
        self.object = form.save()
        
        messages.success(
            self.request, 
            "El libro " + format_html(
                '<a href="{}">{}</a>', 
                reverse(
                    'biblioteca:libro_editar', 
                    kwargs={
                        'pk': self.object.pk}
                        ),
                        self.object.titulo
                        ) + " ha sido creado exitosamente.")

        return super(LibrosCreate, self).form_valid(form)

class LibrosUpdate(UpdateView):
    model = Libro
    form_class = LibroForm
    template_name = 'libros/formulario_libros.html'
    success_url = reverse_lazy('biblioteca:libro_listar')

    def get_context_data(self, **kwargs):
        context = super(LibrosUpdate, self).get_context_data(**kwargs)
        context['vista_type'] = 'Clases'
        context['cancelar_button'] = 'biblioteca:libro_listar'
        return context

    def form_valid(self, form):
            self.object = form.save()
            
            messages.success(
                self.request, 
                "El libro " + format_html(
                    '<a href="{}">{}</a>', 
                    reverse(
                        'biblioteca:libro_editar', 
                        kwargs={
                            'pk': self.object.pk}
                            ),
                            self.object.titulo
                            ) + " ha sido actualizado exitosamente.")
    
            return super(LibrosUpdate, self).form_valid(form)
    

class LibrosDelete(DeleteView):
    model = Libro
    template_name = 'libros/libro_delete.html'
    success_url = reverse_lazy('biblioteca:libro_listar')

    def get_context_data(self, **kwargs):
        context = super(LibrosDelete, self).get_context_data(**kwargs)
        context['vista_type'] = 'Clases'
        context['cancelar_button'] = 'biblioteca:libro_listar'
        return context

    def delete(self, request, *args, **kwargs):
        response = super(LibrosDelete, self).delete(
            request, *args, **kwargs
        )

        messages.success(
            request,
            'El libro fue eliminado exitosamente.'
        )

        return response

