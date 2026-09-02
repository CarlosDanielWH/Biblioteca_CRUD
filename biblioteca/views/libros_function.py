from django.shortcuts import render, redirect
from django.urls import reverse
from biblioteca.models import Libro
from biblioteca.forms import LibroForm
from django.contrib import messages
from django.utils.html import format_html




def listar_libros(request):
    libros = Libro.objects.all()

    return render(request, 'libros/lista_libros.html', {
         'libros':libros, 
         'crear_url':'biblioteca:libro_crear_function',
         'editar_url':'biblioteca:libro_editar_function',
         'eliminar_url':'biblioteca:libro_borrar_function',
         'vista_type': 'Funciones'
         })

def crear_libros(request):
     if request.method == 'POST':
          form = LibroForm(request.POST, request.FILES)
          if form.is_valid():
               form.save()

               messages.success(request, "El libro " + format_html(
                '<a href="{}">{}</a>', 
                reverse('biblioteca:libro_editar_function', 
                        kwargs={
                            'pk': form.instance.pk
                            }
                        ), 
                        form.cleaned_data['titulo']
                        ) + " ha sido creado exitosamente.")
               
               return redirect('biblioteca:libro_listar_function')
     else:
          form = LibroForm()
     return render(request, 'libros/formulario_libros.html', {
          'form':form,
          'vista_type': 'Funciones',
          'cancelar_button': 'biblioteca:libro_listar_function'
          })

def editar_libros(request, pk):
     libro = Libro.objects.get(pk=pk)
     if request.method == 'POST':
          form = LibroForm(request.POST, request.FILES, instance=libro)
          if form.is_valid():
               form.save()

               messages.success(request, "El libro " + format_html(
                               '<a href="{}">{}</a>', 
                               reverse('biblioteca:libro_editar_function', 
                                       kwargs={
                                           'pk': form.instance.pk
                                           }
                                       ), 
                                       form.cleaned_data['titulo']
                                       ) + " ha sido actualizado exitosamente.")
               
               return redirect('biblioteca:libro_listar_function')
     else:
               form = LibroForm(instance=libro)
     return render(request, 'libros/formulario_libros.html', {
          'form':form,
          'vista_type': 'Funciones',
          'cancelar_button': 'biblioteca:libro_listar_function'
          })

def eliminar_libros(request, pk):
     libro = Libro.objects.get(pk=pk)
     if request.method == 'POST':
          libro.delete()

          messages.success(request, 'El libro fue eliminado exitosamente.')

          return redirect('biblioteca:libro_listar_function')
     else:
          return render(request, 'libros/libro_delete.html', {
               'libro':libro,
               'vista_type': 'Funciones',
               'cancelar_button': 'biblioteca:libro_listar_function',
               })
