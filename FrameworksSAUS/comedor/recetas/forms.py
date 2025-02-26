from django import forms
from django.forms import inlineformset_factory
from .models import Receta, IngredientesRecetas, CatalogoMenu, MenuSemanal

# Formulario para el modelo IngredientesRecetas
class IngredientesRecetasForm(forms.ModelForm):
    class Meta:
        model = IngredientesRecetas
        fields = ['insumo', 'cantidad']
"""class IngredientesRecetasForm(forms.ModelForm):
    ""
    Formulario para administrar los ingredientes y cantidades de una receta específica.
    ""

    class Meta:
        model = IngredientesRecetas  # Se asocia al modelo IngredientesRecetas
        fields = ['insumo', 'cantidad']  # Campos a mostrar en el formulario
        widgets = {
            'ingredientes': forms.Select(attrs={'class': 'form-control'}),
        }

    def __init__(self, *args, **kwargs):
        ""
        Inicializa el formulario y aplica clases CSS a los campos de forma personalizada.
        ""
        super().__init__(*args, **kwargs)
        # Actualiza el widget de cada campo para aplicar estilos CSS personalizados
        self.fields['ingredientes'].widget.attrs.update({'class': 'form-control'})
        self.fields['cantidad'].widget.attrs.update({'class': 'form-control'})
"""
# Formset para gestionar múltiples instancias de IngredientesRecetas en una Receta
FormSetIngredientesRecetas = inlineformset_factory(
    Receta,  # Modelo principal
    IngredientesRecetas,  # Modelo relacionado
    form=IngredientesRecetasForm,  # Formulario que se usa para cada instancia del formset
    extra=1  # Número de formularios adicionales vacíos
)

# Formulario principal para crear una receta
class FormReceta(forms.ModelForm):
    """
    Formulario para crear una nueva receta. Incluye campos de nombre, descripción, tiempo, instrucciones e imagen.
    """

    class Meta:
        model = Receta  # Se asocia al modelo Receta
        exclude = ['id','ingredientes']  # Excluye campos del formulario
        widgets = {
            'nombre': forms.TextInput(attrs={'class': 'form-control', 'placeholder': 'Nombre'}),
            'descripcion': forms.TextInput(attrs={'class': 'form-control', 'placeholder': 'Descripción corta de receta'}),
            'hora': forms.NumberInput(attrs={'class': 'form-control', 'placeholder': 'Tiempo en horas'}),
            'minuto': forms.NumberInput(attrs={'class': 'form-control', 'placeholder': 'Tiempo en minutos'}),
            'instrucciones': forms.Textarea(attrs={'class': 'form-control', 'placeholder': 'Pasos para hacer la receta'}),
            'imagen': forms.ClearableFileInput(attrs={'class': 'file-input-container'}),
        }

# Formulario para editar una receta existente
class FormRecetaEditar(forms.ModelForm):
    """
    Formulario para editar una receta existente. Similar a FormReceta pero con clases CSS adicionales.
    """

    class Meta:
        model = Receta
        exclude = ['id','ingredientes']
        widgets = {
            'nombre': forms.TextInput(attrs={'class': 'form-control form-control-lg', 'placeholder': 'Nombre'}),
            'descripcion': forms.TextInput(attrs={'class': 'form-control form-control-lg', 'placeholder': 'Descripción corta de receta'}),
            'hora': forms.NumberInput(attrs={'class': 'form-control form-control-lg', 'placeholder': 'Tiempo en horas'}),
            'minuto': forms.NumberInput(attrs={'class': 'form-control form-control-lg', 'placeholder': 'Tiempo en minutos'}),
            'instrucciones': forms.Textarea(attrs={'class': 'form-control form-control-lg', 'placeholder': 'Pasos para hacer la receta'}),
            'imagen': forms.ClearableFileInput(attrs={'class': 'file-input-container'}),
        }

# Formulario para aplicar filtros opcionales a una receta
class FiltrosReceta(FormReceta):
    """
    Formulario para aplicar filtros a una receta. Configura todos los campos como opcionales.
    """

    def __init__(self, *args, **kwargs):
        super(FiltrosReceta, self).__init__(*args, **kwargs)
        # Hace que todos los campos del formulario sean opcionales
        for field in self.fields:
            self.fields[field].required = False

# Formulario para crear o editar un menú semanal
class FormMenuSemanal(forms.ModelForm):
    """
    Formulario para crear o editar un menú semanal. No incluye el campo de recetas.
    """

    class Meta:
        model = MenuSemanal
        #exclude = ['receta']  # Excluye el campo de recetas
        fields = ['fecha_inicio', 'fecha_fin']
        widgets = {
            'fecha_inicio': forms.DateInput(attrs={'type': 'date', 'class': 'form-control'}),
            'fecha_fin': forms.DateInput(attrs={'type': 'date', 'class': 'form-control'}),
        }

    def __init__(self, *args, **kwargs):
        super(FormMenuSemanal, self).__init__(*args, **kwargs)

# Formulario para crear o editar un catálogo de menús
class FormCatalogoMenu(forms.ModelForm):
    """
    Formulario para crear o editar un catálogo de menús. Excluye el campo de menú semanal.
    """

    class Meta:
        model = CatalogoMenu
        #exclude = ['menuSemanal']  # Excluye el campo de menú semanal
        fields = ['fecha_inicio', 'fecha_fin']
        widgets = {
            'fecha_inicio': forms.DateInput(attrs={'type': 'date', 'class': 'form-control'}),
            'fecha_fin': forms.DateInput(attrs={'type': 'date', 'class': 'form-control'}),
        }

    def __init__(self, *args, **kwargs):
        super(FormCatalogoMenu, self).__init__(*args, **kwargs)

# Formulario para asociar una receta específica a otro modelo o función
class FormAsociarReceta(forms.Form):
    """
    Formulario para asociar una receta específica. Muestra las recetas disponibles como opciones en un campo desplegable.
    """
    receta = forms.ModelChoiceField(
        queryset=Receta.objects.all(),
        widget=forms.Select(attrs={'class': 'form-control'})
    )

# Formulario para asociar un menú específico a otro modelo o función
class FormAsociarMenu(forms.Form):
    """
    Formulario para asociar un menú semanal específico. Muestra los menús semanales disponibles en un campo desplegable.
    """
    menu = forms.ModelChoiceField(
        queryset=MenuSemanal.objects.all(),
        widget=forms.Select(attrs={'class': 'form-control'})
    )
