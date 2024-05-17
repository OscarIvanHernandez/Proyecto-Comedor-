from django import forms
from django.forms import inlineformset_factory
from .models import Receta, IngredientesRecetas, TipoInsumo

class IngredientesRecetasForm(forms.ModelForm):
    class Meta:
        model = IngredientesRecetas
        fields = ['ingredientes', 'cantidad']
    
    widgets = {
            'ingredientes': forms.SelectMultiple(attrs={'class': 'form-control'}),
        }

    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        self.fields['ingredientes'].widget.attrs.update({'class': 'form-control'})
        self.fields['cantidad'].widget.attrs.update({'class': 'form-control'})

FormSetIngredientesRecetas = inlineformset_factory(Receta, IngredientesRecetas, form=IngredientesRecetasForm, extra=1)


class FormReceta(forms.ModelForm):

    class Meta:
        model = Receta
        fields = ['nombre', 'descripcion', 'hora', 'minuto', 'instrucciones', 'imagen']

        widgets = {
            'nombre': forms.TextInput(
                attrs={'class': 'form-control',
                       'placeholder': 'Nombre'}
            ),
            'descripcion': forms.TextInput(
                attrs={'class': 'form-control',
                       'placeholder': 'Descripcion corta de receta'}
            ), 
            'hora': forms.NumberInput(
                attrs={'class': 'form-control',
                       'placeholder': 'Tiempo de hora que tarda la receta'}
            ),
            'minuto': forms.NumberInput(
                attrs={'class': 'form-control',
                       'placeholder': 'Tiempo de minutos que tarda la receta'}
            ),
            'instrucciones': forms.Textarea(
                attrs={'class': 'form-control',
                       'placeholder': 'Pasos a seguir para hacer la receta'}
            ),
            'imagen': forms.ClearableFileInput(
                attrs={'class': 'file-input-container'}
            ),
        }
    ingredientes = forms.ModelChoiceField(queryset=TipoInsumo.objects.all(), label='Ingrediente', required=False)
    cantidad = forms.DecimalField(label='Cantidad', required=False)


class FormRecetaEditar(FormReceta):
    class Meta:
        exclude = ['id']
        model = Receta

        widgets = {
            'nombre': forms.TextInput(
                attrs={'class': 'form-control form-control-lg',
                       'placeholder': 'Nombre'}
            ),
            'descripcion': forms.TextInput(
                attrs={'class': 'form-control form-control-lg',
                       'placeholder': 'Descripcion corta de receta'}
            ), 
            'hora': forms.NumberInput(
                attrs={'class': 'form-control form-control-lg',
                       'placeholder': 'Tiempo de hora que tarda la receta'}
            ),
            'minuto': forms.NumberInput(
                attrs={'class': 'form-control form-control-lg',
                       'placeholder': 'Tiempo de minutos que tarda la receta'}
            ),
            'instrucciones': forms.Textarea(
                attrs={'class': 'form-control form-control-lg textarea',
                       'placeholder': 'Pasos a seguir para hacer la receta'}
            ),
            'ingredientes': forms.SelectMultiple(
                attrs={'class': 'form-control'}
            ),
        }

class FiltrosReceta(FormReceta):
    def __init__(self, *args, **kwargs):
        super(FiltrosReceta, self).__init__(*args, **kwargs)

        for field in self.fields:
            self.fields[field].required = False