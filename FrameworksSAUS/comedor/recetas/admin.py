from django.contrib import admin
from .models import Receta, IngredientesRecetas
from almacen.models import TipoInsumo

class IngredientesRecetasInLine(admin.TabularInline):
    model = IngredientesRecetas
    extra = 1
    autocomplete_fields = ['ingredientes']

class IngredientesAdmin(admin.ModelAdmin):
    search_fields = ('nombre'),
    ordering = ['nombre']

class ReceteAdmin(admin.ModelAdmin):
    inlines = [IngredientesRecetasInLine,]
    list_display = (
        'nombre',
        'descripcion',
        'hora',
        'minuto',
        'instrucciones',
    )

    search_fields = ('nombre',)
    list_filter = ('ingredientes',)

    filter_horizontal = ['ingredientes',]

admin.site.register(TipoInsumo, IngredientesAdmin)
admin.site.register(Receta, ReceteAdmin)
# Register your models here.
