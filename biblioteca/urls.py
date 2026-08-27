from django.conf.urls import url

from .views import LibrosList, LibrosCreate, LibrosUpdate, LibrosDelete
from .views import AutorCreate, AutorList, AutorUpdate, AutorDelete
from .views import EditorCreate, EditorList, EditorUpdate, EditorDelete

from .views import listar_libros, crear_libros, editar_libros, eliminar_libros
from .views import listar_autores, crear_autores, editar_autores, eliminar_autores
from .views import listar_editores, crear_editores, editar_editores, eliminar_editores

urlpatterns = [

    #====================================================#

    #urls libros con clases
    url(r'^libro/class/listar/$', LibrosList.as_view(), name='libro_listar'),
    url(r'^libro/class/crear/$', LibrosCreate.as_view(), name='libro_crear'),
    url(r'^libro/class/editar/(?P<pk>\d+)/$', LibrosUpdate.as_view(), name='libro_editar'),
    url(r'^libro/class/borrar/(?P<pk>\d+)/$', LibrosDelete.as_view(), name='libro_borrar'),

    #url libros con funciones
    url(r'^libro/function/listar/$',listar_libros, name='libro_listar_function'),
    url(r'^libro/function/crear/$',crear_libros, name='libro_crear_function'),
    url(r'^libro/function/editar/(?P<pk>\d+)/$', editar_libros, name='libro_editar_function'),
    url(r'^libro/function/borrar/(?P<pk>\d+)/$', eliminar_libros, name='libro_borrar_function'),

    #====================================================#

    #urls autores con clases
    url(r'^autor/class/listar/$', AutorList.as_view(), name='autor_listar'),
    url(r'^autor/class/crear/$', AutorCreate.as_view(), name='autor_crear'),
    url(r'^autor/class/editar/(?P<pk>\d+)/$', AutorUpdate.as_view(), name='autor_editar'),
    url(r'^autor/class/borrar/(?P<pk>\d+)/$', AutorDelete.as_view(), name='autor_borrar'),

    #urls autores con funciones
    url(r'^autor/function/listar/$',listar_autores, name='autor_listar_function'),
    url(r'^autor/function/crear/$',crear_autores, name='autor_crear_function'),
    url(r'^autor/function/editar/(?P<pk>\d+)/$', editar_autores, name='autor_editar_function'),
    url(r'^autor/function/borrar/(?P<pk>\d+)/$', eliminar_autores, name='autor_borrar_function'),

    #====================================================#

    #urls editores con clases
    url(r'^editor/class/listar/$', EditorList.as_view(), name='editor_listar'),
    url(r'^editor/class/crear/$', EditorCreate.as_view(), name='editor_crear'),
    url(r'^editor/class/editar/(?P<pk>\d+)/$', EditorUpdate.as_view(), name='editor_editar'),
    url(r'^editor/class/borrar/(?P<pk>\d+)/$', EditorDelete.as_view(), name='editor_borrar'),

    #url editores con funciones
    url(r'^editor/function/listar/$',listar_editores, name='editor_listar_function'),
    url(r'^editor/function/crear/$',crear_editores, name='editor_crear_function'),
    url(r'^editor/function/editar/(?P<pk>\d+)/$', editar_editores, name='editor_editar_function'),
    url(r'^editor/function/borrar/(?P<pk>\d+)/$', eliminar_editores, name='editor_borrar_function'),
    
    #====================================================#

]