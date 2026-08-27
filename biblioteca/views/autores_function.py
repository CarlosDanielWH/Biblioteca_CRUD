from django.shortcuts import render, redirect

from biblioteca.models import Autor
from biblioteca.forms import AutorForm

def listar_autores(request):
    autores = Autor.objects.all()
    return render(request, 'autores/lista_autores.html', {
        'autores':autores,
        'crear_url':'biblioteca:autor_crear_function',
        'editar_url': 'biblioteca:autor_editar_function',
        'eliminar_url': 'biblioteca:autor_borrar_function',
        'vista_type': 'Funciones'
        })

def crear_autores(request):
    if request.method == 'POST':
        form = AutorForm(request.POST)
        if form.is_valid():
            form.save()
            return redirect('biblioteca:autor_listar_function')
    else:
        form = AutorForm()
    return render(request, 'autores/formulario_autor.html', {
        'form':form,
        'cancelar_button': 'biblioteca:autor_listar_function',
        'vista_type': 'Funciones',
        })

def editar_autores(request, pk):
    autor = Autor.objects.get(pk=pk)
    if request.method == 'POST':
        form = AutorForm(request.POST, instance=autor)
        if form.is_valid():
            form.save()
            return redirect('biblioteca:autor_listar_function')
    else:
        form = AutorForm(instance=autor)
    return render(request, 'autores/formulario_autor.html', {
        'form':form,
        'cancelar_button': 'biblioteca:autor_listar_function',
        'vista_type': 'Funciones',
        })

def eliminar_autores(request, pk):
    autor = Autor.objects.get(pk=pk)
    if request.method == 'POST':
        autor.delete()
        return redirect('biblioteca:autor_listar_function')
    else:
        return render(request, 'autores/autor_delete.html', {
            'autor':autor,
            'cancelar_button': 'biblioteca:autor_listar_function',
            'vista_type': 'Funciones',
            })