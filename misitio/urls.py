from django.conf.urls import url, include
from django.contrib import admin
from biblioteca import views
from contactos.views import contactos
from .views import home

from django.conf import settings
from django.conf.urls.static import static


urlpatterns = [
    url(r'^admin/', admin.site.urls),
    url(r'^buscar/$', views.buscar),
    url(r'^contactos/$', contactos, name='contactos'),
    url(r'^biblioteca/', include('biblioteca.urls', namespace="biblioteca")),
    url(r'^$', home, name='home'),



] + static(settings.MEDIA_URL, document_root=settings.MEDIA_ROOT)
