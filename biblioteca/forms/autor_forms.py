from django import forms
from biblioteca.models import Autor

class AutorForm(forms.ModelForm):
    class Meta:
        model = Autor

        fields = [
             'nombre',
             'apellidos',
             'email',
        ]
        labels = {
             'nombre': 'nombre',
             'apellidos': 'apellidos',
             'email': 'email',
        }
        widgets = {
             'nombre': forms.TextInput(),
             'apellidos': forms.TextInput(),
             'email': forms.EmailInput(),
        }

    def clean_nombre(self):
          nombre = self.cleaned_data['nombre']
          if any(caracter.isdigit() for caracter in nombre):
               raise forms.ValidationError('El nombre no puede contener numeros.')
          return nombre
    
    def clean_apellidos(self):
              apellidos = self.cleaned_data['apellidos']
              if any(caracter.isdigit() for caracter in apellidos):
                   raise forms.ValidationError('El apellido no puede contener numeros.')
              return apellidos
