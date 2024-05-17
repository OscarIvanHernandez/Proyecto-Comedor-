from django import forms
from django.forms import inlineformset_factory
from .models import Producto, Recepcion, ProductosRecepciones


class FormProducto(forms.ModelForm):
    class Meta:
        model = Producto
        fields = '__all__'

        widgets = {
            'proveedor' : forms.Select(
                attrs={'class': 'form-control form-control-lg', 'placeholder': 'Proveedor'}
            ),
            'producto': forms.TextInput(
                attrs={'class': 'form-control form-control-lg',
                       'placeholder': 'Nombre del Producto'}
            ),
            'cantidad' : forms.NumberInput(
                attrs={'class': 'form-control form-control-lg', 'placeholder': 'Cantidad'}
            ),
            'temperatura' : forms.Select(
                attrs={'class': 'form-control form-control-lg', 'placeholder': 'Temperatura'}
            ),
            'color' : forms.Select(
                attrs={'class': 'form-control form-control-lg', 'placeholder': 'Color'}
            ),
            'olor' : forms.Select(
                attrs={'class': 'form-control form-control-lg', 'placeholder': 'Olor'}
            ),
            'aspecto' : forms.Select(
                attrs={'class': 'form-control form-control-lg', 'placeholder': 'Aspecto'}
            ),
            'empaque' : forms.Select(
                attrs={'class': 'form-control form-control-lg', 'placeholder': 'Empaque'}
            ),
            'resultado' : forms.Select(
                attrs={'class': 'form-control form-control-lg', 'placeholder': 'Resultado'}
            ),
            'nolote': forms.TextInput(
                attrs={'class': 'form-control form-control-lg',
                       'placeholder': 'Numero de Lote'}
            ),
            'caducidad': forms.DateInput(
                attrs={'class': 'form-control form-control-lg',
                       'placeholder': 'Fecha Caducidad',
                       'type': 'date'}
            ),
        }




class FiltrosProducto(FormProducto):
    def __init__(self, *args, **kwargs):
        super(FiltrosProducto, self).__init__(*args, **kwargs)

        for field in self.fields:
            self.fields[field].required = False

################### INICIO PRUEBA DE FORMULARIO DINAMICO #############
class ProductosRecepcionesForm(forms.ModelForm):
    class Meta:
        model = ProductosRecepciones
        fields = ['productos']
    
    widgets = {
            'productos': forms.SelectMultiple(attrs={'class': 'form-control'}),
        }

    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        self.fields['productos'].widget.attrs.update({'class': 'form-control'})
        #self.fields['cantidad'].widget.attrs.update({'class': 'form-control'})

FormSetProductosRecepciones = inlineformset_factory(Recepcion, ProductosRecepciones, form=ProductosRecepcionesForm, extra=1)



class FormRecepcion(forms.ModelForm):
    class Meta:
        model = Recepcion
        fields = '__all__'

        widgets = {
            'dia': forms.DateInput(
                attrs={'class': 'form-control form-control-lg',
                       'placeholder': 'Fecha',
                       'type': 'date'}
            ),
            'hora': forms.NumberInput(
                attrs={'class': 'form-control',
                       'placeholder': 'Hora actual'}
            ),
            'responsable': forms.TextInput(attrs={'placeholder': 'Nombre del respnsable'}),
        }



class FiltrosRecepcion(FormRecepcion):
    def __init__(self, *args, **kwargs):
        super(FiltrosRecepcion, self).__init__(*args, **kwargs)

        for field in self.fields:
            self.fields[field].required = False


class FormRecepcionEditar(forms.ModelForm):
    class Meta:
        model = Recepcion
        fields = '__all__'

        widgets = {
            'dia': forms.DateInput(
                attrs={'class': 'form-control form-control-lg',
                       'placeholder': 'Fecha',
                       'type': 'date'}
            ),
            'hora': forms.NumberInput(
                attrs={'class': 'form-control',
                       'placeholder': 'Hora actual'}
            ),
            'responsable': forms.TextInput(
                attrs={'placeholder': 'Nombre del responsable'}),
        }