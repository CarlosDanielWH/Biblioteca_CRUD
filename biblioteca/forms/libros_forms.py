from django import forms
from biblioteca.models import Libro
import datetime

class LibroForm(forms.ModelForm):

     fecha_publicacion = forms.DateField(
         required=False,
         input_formats=['%d/%m/%Y'],
         error_messages={
                'required': 'Agregue una fecha correcta',
                'invalid': 'La fecha debe tener el formato DD/MM/YYYY.'
         },
         widget=forms.DateInput(
             format='%d/%m/%Y',
             attrs={'class': 'form-control',
                    'placeholder': 'DD/MM/YYYY'
                    })
                    )
     class Meta:
             model = Libro

             fields = [
                  'titulo',
                  'autores',
                  'editor',
                  'fecha_publicacion',
                  'portada',
                  
             ]
             labels = {
                  'titulo': 'titulo',
                  'autores': 'autores',
                  'editor': 'editor',
                  'fecha_publicacion': 'fecha_publicacion',
                  'portada': 'portada',
                  
             }
             widgets = {
                  'titulo': forms.TextInput(),
                  'autores': forms.SelectMultiple(),
                  'editor': forms.Select(),
                  #'fecha_publicacion': forms.DateInput(format='%d/%m/%Y', 
                   #                                    attrs={'class': 'form-control',
                    #                                          'placeholder': 'DD/MM/YYYY',}),
                  'portada': forms.ClearableFileInput(),
             }

     def clean_fecha_publicacion(self):
          fecha_publicacion = self.cleaned_data.get('fecha_publicacion')
          hoy = datetime.date.today()

          if fecha_publicacion and fecha_publicacion > hoy:
               raise forms.ValidationError('La fecha de publicacion no puede ser mayor a la fecha actual.')
          
          elif fecha_publicacion and fecha_publicacion < datetime.date(1900, 1, 1):
               raise forms.ValidationError('La fecha de publicacion no puede ser menor a 01/01/1900.')

          return fecha_publicacion

     

        