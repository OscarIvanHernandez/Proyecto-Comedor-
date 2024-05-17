from django import forms
from .models import TipoInsumo, Insumo, TipoInsumoLimpieza, InsumoLimpieza


###################################################### TIPO INSUMO ######################################################
class FormTipoInsumo(forms.ModelForm):

    class Meta:
        model = TipoInsumo
        fields = '__all__'

        widgets = {
            'nombre': forms.TextInput(
                attrs={'class': 'form-control form-control-lg', 'placeholder': 'Nombre'}
            ),
            'unidad_medida': forms.TextInput(
                attrs={'class': 'form-control form-control-lg', 'placeholder': 'Unidad de medida'}
            ),
            'grupo_alimenticio' : forms.Select(
                attrs={'class': 'form-control form-control-lg', 'placeholder': 'Grupo alimenticio'}
            ),
            'cantidad_sugerida' : forms.TextInput(
                attrs={'class': 'form-control form-control-lg', 'placeholder': 'cantidad sugerida'}
            ),
            'unidad' : forms.Select(
                attrs={'class': 'form-control form-control-lg', 'placeholder': 'Unidad de medida'}
            ),
            'peso_bruto_redondeado' : forms.NumberInput(
                attrs={'class': 'form-control form-control-lg', 'placeholder': 'Peso bruto redondeado'}
            ),
            'peso_neto' : forms.NumberInput(
                attrs={'class': 'form-control form-control-lg', 'placeholder': 'Peso neto'}
            ),
            'energia' : forms.NumberInput(
                attrs={'class': 'form-control form-control-lg', 'placeholder': 'Energía'}
            ),
            'proteina' : forms.NumberInput(
                attrs={'class': 'form-control form-control-lg', 'placeholder': 'Proteina'}
            ),
            'lipidos' : forms.NumberInput(
                attrs={'class': 'form-control form-control-lg', 'placeholder': 'Lípidos'}
            ),
            'hidratos_de_carbono' : forms.NumberInput(
                attrs={'class': 'form-control form-control-lg', 'placeholder': 'Hidratos de carbono'}
            ),
            'fibra' : forms.NumberInput(
                attrs={'class': 'form-control form-control-lg', 'placeholder': 'Fibra'}
            ),
            'vitamina_a' : forms.NumberInput(
                attrs={'class': 'form-control form-control-lg', 'placeholder': 'Vitamina A'}
            ),
            'acido_ascorbico' : forms.NumberInput(
                attrs={'class': 'form-control form-control-lg', 'placeholder': 'Ácido Ascórbico'}
            ),
            'acido_folico' : forms.NumberInput(
                attrs={'class': 'form-control form-control-lg', 'placeholder': 'Ácido fólico'}
            ),
            'hierro_no_hem' : forms.NumberInput(
                attrs={'class': 'form-control form-control-lg', 'placeholder': 'Hierro NO HEM'}
            ),
            'potasio' : forms.NumberInput(
                attrs={'class': 'form-control form-control-lg', 'placeholder': 'Potasio'}
            ),
            'colesterol' : forms.NumberInput(
                attrs={'class': 'form-control form-control-lg', 'placeholder': 'Colesterol'}
            ),
            'calcio' : forms.NumberInput(
                attrs={'class': 'form-control form-control-lg', 'placeholder': 'Calcio'}
            ),
            'hierro' : forms.NumberInput(
                attrs={'class': 'form-control form-control-lg', 'placeholder': 'Hierro'}
            ),
            'selenio' : forms.NumberInput(
                attrs={'class': 'form-control form-control-lg', 'placeholder': 'Selenio'}
            ),
            'sodio' : forms.NumberInput(
                attrs={'class': 'form-control form-control-lg', 'placeholder': 'Sodio'}
            ),
            'ag_saturados' : forms.NumberInput(
                attrs={'class': 'form-control form-control-lg', 'placeholder': 'AG saturados'}
            ),
            'ag_monosaturados' : forms.NumberInput(
                attrs={'class': 'form-control form-control-lg', 'placeholder': 'AG monosaturados'}
            ),
            'ag_poliinsaturados' : forms.NumberInput(
                attrs={'class': 'form-control form-control-lg', 'placeholder': 'AG poliinsaturados'}
            ),
            'fosforo' : forms.NumberInput(
                attrs={'class': 'form-control form-control-lg', 'placeholder': 'Fósforo'}
            ),
            'azucar_por_equivalente' : forms.NumberInput(
                attrs={'class': 'form-control form-control-lg', 'placeholder': 'Azucar por equivalente'}
            ),
            'indice_glicemico' : forms.NumberInput(
                attrs={'class': 'form-control form-control-lg', 'placeholder': 'Índice glicémico'}
            ),
            'carga_glicemica' : forms.NumberInput(
                attrs={'class': 'form-control form-control-lg', 'placeholder': 'Carga glicémica'}
            ),
            'etanol' : forms.NumberInput(
                attrs={'class': 'form-control form-control-lg', 'placeholder': 'Etanol'}
            ),
        }


class FormTipoIngredienteEditar(FormTipoInsumo):
    class Meta:
        exclude = ['id']
        model = TipoInsumo

        widgets = {
            'nombre': forms.TextInput(
                attrs={'class': 'form-control form-control-lg',
                       'placeholder': 'Nombre'}
            ),
            'unidad_medida': forms.TextInput(
                attrs={'class': 'form-control form-control-lg',
                       'placeholder': 'Unidad de medida'}
            ),
        }


class FiltrosTipoInsumo(FormTipoInsumo):
    def __init__(self, *args, **kwargs):
        super(FiltrosTipoInsumo, self).__init__(*args, **kwargs)

        for field in self.fields:
            self.fields[field].required = False


###################################################### INSUMO ######################################################
class FormInsumo(forms.ModelForm):

    class Meta:
        model = Insumo
        fields = '__all__'

        widgets = {
            'tipo_insumo': forms.Select(
                attrs={'class': 'form-control form-control-lg'}
            ),
            'nombre': forms.TextInput(
                attrs={'class': 'form-control form-control-lg',
                       'placeholder': 'Nombre'}
            ),
            'codigo': forms.TextInput(
                attrs={'class': 'form-control form-control-lg',
                       'placeholder': 'Código'}
            ),
            'cantidad': forms.NumberInput(
                attrs={'class': 'form-control form-control-lg',
                       'placeholder': 'Cantidad'}
            ),
            'numero_lote': forms.TextInput(
                attrs={'class': 'form-control form-control-lg',
                       'placeholder': 'Número de Lote'}
            ),
            'fecha_caducidad': forms.DateInput(
                attrs={'class': 'form-control form-control-lg',
                       'placeholder': 'Fecha de Caducidad',
                       'type': 'date'}
            ),
            'proveedor': forms.TextInput(
                attrs={'class': 'form-control form-control-lg',
                       'placeholder': 'Proveedor'}
            ),
            'tipo': forms.Select(
                attrs={'class': 'form-control form-control-lg'}
            ),
        }


class FormInsumoEditar(FormTipoInsumo):
    class Meta:
        exclude = ['id']
        model = Insumo

        widgets = {
            'nombre': forms.TextInput(
                attrs={'class': 'form-control form-control-lg',
                       'placeholder': 'Nombre'}
            ),
            #'codigo': forms.TextInput(
            #    attrs={'class': 'form-control form-control-lg',
            #           'placeholder': 'Código'}
            #),
            'cantidad': forms.NumberInput(
                attrs={'class': 'form-control form-control-lg',
                       'placeholder': 'Cantidad'}
            ),
            'numero_lote': forms.TextInput(
                attrs={'class': 'form-control form-control-lg',
                       'placeholder': 'Número de lote'}
            ),
            'fecha_caducidad': forms.DateInput(
                attrs={'class': 'form-control form-control-lg',
                       'placeholder': 'Fecha de caducidad',
                       'type': 'date'}
            ),
            'proveedor': forms.TextInput(
                attrs={'class': 'form-control form-control-lg',
                       'placeholder': 'Proveedor'}
            ),
            'tipo': forms.Select(
                attrs={'class': 'form-control form-control-lg',
                       'placeholder': 'Tipo de insumo'}
            ),
        }


class FiltrosInsumo(FormInsumo):
    tipo = forms.ModelChoiceField(queryset=TipoInsumo.objects.all(), empty_label="Tipo de insumo", 
                                  required=False, widget=forms.Select(attrs={'class': 'form-control form-control-lg'}))

    def __init__(self, *args, **kwargs):
        super(FiltrosInsumo, self).__init__(*args, **kwargs)

        for field in self.fields:
            self.fields[field].required = False

###################################################### TIPO INSUMO LIMPIEZA ######################################################
class FormTipoInsumoLimpieza(forms.ModelForm):

    class Meta:
        model = TipoInsumoLimpieza
        fields = '__all__'

        widgets = {
            'nombre': forms.TextInput(
                attrs={'class': 'form-control form-control-lg', 'placeholder': 'Nombre'}
            ),
            'limite': forms.NumberInput(
                attrs={'class': 'form-control form-control-lg', 'placeholder': 'Cantidad mínima'}
            ),
        }


class FormTipoInsumoLimpiezaEditar(FormTipoInsumoLimpieza):
    class Meta:
        exclude = ['id']
        model = TipoInsumoLimpieza

        widgets = {
            'nombre': forms.TextInput(
                attrs={'class': 'form-control form-control-lg', 'placeholder': 'Nombre'}
            ),
            'limite': forms.NumberInput(
                attrs={'class': 'form-control form-control-lg', 'placeholder': 'Cantidad mínima'}
            ),
        }


class FiltrosTipoInsumoLimpieza(FormTipoInsumoLimpieza):
    def __init__(self, *args, **kwargs):
        super(FiltrosTipoInsumoLimpieza, self).__init__(*args, **kwargs)

        for field in self.fields:
            self.fields[field].required = False


###################################################### INSUMO LIMPIEZA ######################################################
class FormInsumoLimpieza(forms.ModelForm):

    class Meta:
        model = InsumoLimpieza
        fields = '__all__'

        widgets = {
            'tipo_insumo_limpieza': forms.Select(
                attrs={'class': 'form-control form-control-lg'}
            ),
            'cantidad': forms.NumberInput(
                attrs={'class': 'form-control form-control-lg', 'placeholder': 'Cantidad'}
            )
        }


class FormInsumoLimpiezaEditar(FormInsumoLimpieza):
    class Meta:
        exclude = ['id']
        model = InsumoLimpieza

        widgets = {
            'tipo_insumo_limpieza': forms.Select(
                attrs={'class': 'form-control form-control-lg'}
            ),
            'cantidad': forms.NumberInput(
                attrs={'class': 'form-control form-control-lg', 'placeholder': 'Cantidad'}
            )
        }


class FiltrosInsumoLimpieza(FormInsumoLimpieza):
    def __init__(self, *args, **kwargs):
        super(FiltrosInsumoLimpieza, self).__init__(*args, **kwargs)

        for field in self.fields:
            self.fields[field].required = False

###################################################### PDF ######################################################
class SeleccionInsumosForm(forms.Form):
    insumos = forms.ModelMultipleChoiceField(
        queryset=Insumo.objects.all(),
        widget=forms.CheckboxSelectMultiple(attrs={'class': 'form-check-input'}),
        label='Insumos',
    )

    def __init__(self, *args, **kwargs):
        super(SeleccionInsumosForm, self).__init__(*args, **kwargs)
        for insumo in self.fields['insumos'].queryset:
            cantidad_key = f'cantidad_{insumo.id}'
            self.fields[cantidad_key] = forms.IntegerField(
                label=insumo.nombre,
                min_value=0,
                initial=0,
                widget=forms.NumberInput(attrs={'class': 'form-control'}),
            )

    def clean(self):
        cleaned_data = super().clean()
        insumos_seleccionados = cleaned_data.get('insumos', [])
        for insumo in insumos_seleccionados:
            cantidad_key = f'cantidad_{insumo.id}'
            cantidad = cleaned_data.get(cantidad_key)
            # Realiza validaciones personalizadas si es necesario
            if cantidad is not None and cantidad < 0:
                self.add_error(cantidad_key, 'La cantidad debe ser mayor o igual a cero.')
        return cleaned_data

class SeleccionInsumosLimpiezaForm(forms.Form):
    insumos_limpieza = forms.ModelMultipleChoiceField(
        queryset=InsumoLimpieza.objects.all(),
        widget=forms.CheckboxSelectMultiple(attrs={'class': 'form-check-input'}),
        label='Insumos de Limpieza',
    )

    def __init__(self, *args, **kwargs):
        super(SeleccionInsumosLimpiezaForm, self).__init__(*args, **kwargs)
        for insumo_limpieza in self.fields['insumos_limpieza'].queryset:
            cantidad_key = f'cantidad_a_pedir_{insumo_limpieza.id}'
            self.fields[cantidad_key] = forms.IntegerField(
                label=insumo_limpieza.tipo_insumo_limpieza.nombre,
                min_value=0,
                initial=0,
                widget=forms.NumberInput(attrs={'class': 'form-control'}),
            )

    def clean(self):
        cleaned_data = super().clean()
        insumos_limpieza_seleccionados = cleaned_data.get('insumos_limpieza', [])
        for insumo_limpieza in insumos_limpieza_seleccionados:
            cantidad_key = f'cantidad_a_pedir_{insumo_limpieza.id}'
            cantidad = cleaned_data.get(cantidad_key)
            # Realiza validaciones personalizadas si es necesario
            if cantidad is not None and cantidad < 0:
                self.add_error(cantidad_key, 'La cantidad debe ser mayor o igual a cero.')
        return cleaned_data