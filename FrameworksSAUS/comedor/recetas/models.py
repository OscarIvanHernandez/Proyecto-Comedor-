from decimal import Decimal
from django.db import models
from .validadores import imagen_validador
from almacen.models import TipoInsumo

# Modelo para representar una receta
class Receta(models.Model):
    # Nombre de la receta, máximo 80 caracteres
    nombre = models.CharField(max_length=80)
    # Descripción detallada de la receta, máximo 1000 caracteres
    descripcion = models.CharField(max_length=1000)
    # Tiempo de preparación en horas (número entero pequeño)
    hora = models.SmallIntegerField('Hora(s)')
    # Tiempo de preparación en minutos (número entero pequeño)
    minuto = models.SmallIntegerField('Minuto(s)')
    # Ingredientes asociados a la receta, usando una relación ManyToMany con TipoInsumo a través del modelo IngredientesRecetas
    ingredientes = models.ManyToManyField(TipoInsumo, through='IngredientesRecetas', blank=True)
    # Instrucciones para la preparación, campo opcional de texto
    instrucciones = models.TextField(blank=True, null=True)
    # Opciones de días de la semana para programar la receta
    DIAS_CHOICES = [
        ('L', 'Lunes'),
        ('M', 'Martes'),
        ('MI', 'Miércoles'),
        ('J', 'Jueves'),
        ('V', 'Viernes'),
        ('S', 'Sábado'),
        ('D', 'Domingo'),
    ]
    # Opciones de turnos del día para programar la receta
    TURNOS_CHOICES = [
        ('M', 'Matutino'),
        ('V', 'Vespertino'),
        ('N', 'Nocturno'),
    ]
    # Día en que se sirve la receta, basado en DIAS_CHOICES
    dia = models.CharField(max_length=2, choices=DIAS_CHOICES, default='L')
    # Turno en que se sirve la receta, basado en TURNOS_CHOICES, opcional
    turno = models.CharField(max_length=2, choices=TURNOS_CHOICES, blank=True, null=True)
    # Imagen opcional de la receta, con validador personalizado
    imagen = models.ImageField('Foto de platillo', upload_to='img_recetas', blank=True, null=True, validators=[imagen_validador])
    
    # Representación en cadena del modelo
    def __str__(self):
        return f"{self.nombre}-{self.descripcion}-{self.imagen}"
    
    def calcular_valor_nutricional(self):
        """Calcula el valor nutricional total de la receta."""
        # Se añaden campos para cada calculo necesario por insumo.
        valores_totales = {
            'energia': 0,
            'proteina': 0,
            'lipidos': 0,
            'hidratos_de_carbono': 0,
            'fibra': Decimal(0),
            'vitamina_a': Decimal(0),
            'acido_ascorbico': Decimal(0),
            'hierro': Decimal(0),
            'calcio': Decimal(0),
            'sodio': Decimal(0),
            'potasio': Decimal(0),
            'fosforo': Decimal(0),
        }

        # Se itera sobre los ingredientes asociados a la receta
        for ingrediente in self.ingredientesrecetas_set.all():
            insumo = ingrediente.insumo
            cantidad = Decimal(ingrediente.cantidad)  
            # Calcular los valores nutricionales proporcional a la cantidad utilizada
            valores_totales['energia'] += insumo.energia * cantidad / Decimal(100)
            valores_totales['proteina'] += insumo.proteina * cantidad / Decimal(100)
            valores_totales['lipidos'] += insumo.lipidos * cantidad / Decimal(100)
            valores_totales['hidratos_de_carbono'] += insumo.hidratos_de_carbono * cantidad / Decimal(100)
            valores_totales['fibra'] += insumo.fibra * cantidad / Decimal(100)
            valores_totales['vitamina_a'] += insumo.vitamina_a * cantidad / Decimal(100)
            valores_totales['acido_ascorbico'] += insumo.acido_ascorbico * cantidad / Decimal(100)
            valores_totales['hierro'] += insumo.hierro * cantidad / Decimal(100)
            valores_totales['calcio'] += insumo.calcio * cantidad / Decimal(100)
            valores_totales['sodio'] += insumo.sodio * cantidad / Decimal(100)
            valores_totales['potasio'] += insumo.potasio * cantidad / Decimal(100)
            valores_totales['fosforo'] += insumo.fosforo * cantidad / Decimal(100)

        return valores_totales
    
# Modelo para especificar ingredientes y cantidades en una receta
class IngredientesRecetas(models.Model):
    receta = models.ForeignKey(Receta, on_delete=models.CASCADE)
    insumo = models.ForeignKey(TipoInsumo, on_delete=models.CASCADE)
    cantidad = models.DecimalField(max_digits=10, decimal_places=2)  # Cantidad específica del insumo

    def __str__(self):
        return f"{self.insumo.nombre} - {self.cantidad} ({self.receta.nombre})"

    class Meta:
        db_table = 'receta_ingredientes'

# Modelo para representar un menú semanal
class MenuSemanal(models.Model):
    # Fecha inicio del menú semanal
    fecha_inicio = models.DateField()
    # Fecha fin del menú semanal
    fecha_fin = models.DateField()
    # Relación ManyToMany con Receta, un menú semanal puede tener múltiples recetas
    receta = models.ManyToManyField(Receta)

    # Representación en cadena del modelo
    def __str__(self):
        return f"Menú {self.fecha_inicio} - {self.fecha_fin}"

# Modelo para representar un catálogo de menús
class CatalogoMenu(models.Model):
    # Fecha inicio del catálogo de menús
    fecha_inicio = models.DateField()
    # Fecha fin del catálogo
    fecha_fin = models.DateField()
    # Relación ManyToMany con MenuSemanal, permite que un catálogo incluya múltiples menús semanales
    menuSemanal = models.ManyToManyField(MenuSemanal)

    # Representación en cadena del modelo
    def __str__(self):
        return f"Catálogo {self.fecha_inicio} - {self.fecha_fin}"


