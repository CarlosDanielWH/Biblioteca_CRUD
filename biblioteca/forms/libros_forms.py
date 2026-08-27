from django import forms
from biblioteca.models import Libro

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

        