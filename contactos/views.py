from django.core.mail import send_mail
from django.http import HttpResponseRedirect
from django.shortcuts import render 
from .forms import FormularioContactos

'''
def contactos(request):
    errors = []
    if request.method == 'POST':
        if not request.POST.get('asunto', ''):
            errors.append('Introduzca el asunto.')
        if not request.POST.get('mensaje', ''):
            errors.append('Introduzca un mensaje')
        if request.POST.get('email') and '@' not in request.POST['email']:
            errors.append('Introduzca una direccion de email valida')
        if not errors:
            send_mail(request.POST['asunto'], 
                      request.POST['mensaje'],
                      request.POST.get('email','noreply@example.com'),
                      ['siteowner@example.com'],
                      )
            return HttpResponseRedirect('/contactos/gracias/')
    return render(request,'formulario-contactos.html', {'errors':errors,
                                                        'asunto':request.POST.get('asunto',''),
                                                        'mensaje':request.POST.get('mensaje',''),
                                                        'email':request.POST.get('email',''),
                                                        })
'''

def contactos(request):
    if request.method == 'POST':
        form = FormularioContactos(request.POST) #PERMITE NO PERDER LOS DATOS
        if form.is_valid():
            cd = form.cleaned_data
            send_mail(
                cd['asunto'], 
                cd['mensaje'],
                cd.get('email','noreply@example.com'),
                    ['siteowner@example.com'],
            )
            return render(request, 'home.html', {})
    else:
        form=FormularioContactos(initial={'asunto':'Adoro tu sitio!'})
    return render(request, 'formulario-contactos.html', {'form':form})


