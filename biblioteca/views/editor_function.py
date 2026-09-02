from django.shortcuts import render, redirect

from biblioteca.models import Editor
from biblioteca.forms import EditorForm
from django.contrib import messages
from django.utils.html import format_html
from django.urls import reverse


def listar_editores(request):
    editores = Editor.objects.all()
    return render(request, 'editores/lista_editores.html', {
        'editores':editores,
        'crear_url':'biblioteca:editor_crear_function',
        'editar_url': 'biblioteca:editor_editar_function',
        'eliminar_url': 'biblioteca:editor_borrar_function',
        'vista_type': 'Funciones',
        })

def crear_editores(request):
    if request.method == 'POST':
        form = EditorForm(request.POST)
        if form.is_valid():
            form.save()

            messages.success(request, "El editor " + format_html(
             '<a href="{}">{}</a>', 
             reverse('biblioteca:editor_editar_function', 
                     kwargs={
                         'pk': form.instance.pk
                         }
                     ), 
                     form.cleaned_data['nombre']
                     ) + " ha sido creado exitosamente.")
            return redirect('biblioteca:editor_listar_function')
    else:
        form = EditorForm()
    return render(request, 'editores/formulario_editores.html', {
        'form':form,
        'cancelar_button': 'biblioteca:editor_listar_function',
        'vista_type': 'Funciones',
        })

def editar_editores(request, pk):
    editor = Editor.objects.get(pk=pk)
    if request.method == 'POST':
        form = EditorForm(request.POST, instance=editor)
        if form.is_valid():
            form.save()
            messages.success(request, "El editor " + format_html(
                            '<a href="{}">{}</a>', 
                            reverse('biblioteca:editor_editar_function', 
                                    kwargs={
                                        'pk': form.instance.pk
                                        }
                                    ),
                            form.cleaned_data['nombre']
                            ) + " ha sido actualizado exitosamente.")
            return redirect('biblioteca:editor_listar_function')
    else:
        form = EditorForm(instance=editor)
    return render(request, 'editores/formulario_editores.html', {
        'form':form,
        'cancelar_button': 'biblioteca:editor_listar_function',
        'vista_type': 'Funciones',
        })

def eliminar_editores(request, pk):
    editor = Editor.objects.get(pk=pk)
    if request.method == 'POST':
        editor.delete()
        
        messages.success(request, 'El editor fue eliminado exitosamente.')

        return redirect('biblioteca:editor_listar_function')
    else:
        return render(request, 'editores/editor_delete.html', {
            'editor':editor,
            'cancelar_button': 'biblioteca:editor_listar_function',
            'vista_type': 'Funciones',
            })