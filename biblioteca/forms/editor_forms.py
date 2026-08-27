from django import forms

from biblioteca.models import Editor

class EditorForm(forms.ModelForm):
    class Meta:
        model = Editor

        fields = [
             'nombre',
             'domicilio',
             'ciudad',
             'estado',
             'pais',
             'website',
        ]
        labels = {
             'nombre': 'nombre',
             'domicilio':'domicilio',
             'ciudad':'ciudad',
             'estado':'estado',
             'pais':'pais',
             'website':'website',
        }
        widgets = {
             'nombre' : forms.TextInput(),
             'domicilio' : forms.TextInput(),
             'ciudad' : forms.TextInput(),
             'estado' : forms.TextInput(),
             'pais' : forms.TextInput(),
             'website' : forms.TextInput(),        
        }
    def clean_nombre(self):
          nombre = self.cleaned_data['nombre']
          if any(caracter.isdigit() for caracter in nombre):
               raise forms.ValidationError('El nombre no puede contener numeros.')
          return nombre