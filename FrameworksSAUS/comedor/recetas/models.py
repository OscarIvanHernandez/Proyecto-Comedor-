from django.db import models
from .validadores import imagen_validador
from almacen.models import TipoInsumo

#class Ingredientes(models.Model):
#    ingrediente = models.CharField('Ingrediente',max_length=50)
#   
#    def __str__(self):
#        return self.ingrediente

class Receta(models.Model):
    nombre = models.CharField(max_length=80)
    descripcion = models.CharField(max_length=1000)
    hora = models.SmallIntegerField('Hora(s)')
    minuto = models.SmallIntegerField('Minuto(s)')
    ingredientes = models.ManyToManyField(TipoInsumo,through='IngredientesRecetas',blank=True)
    instrucciones = models.TextField(blank=True, null=True)
    DIAS_CHOICES = [
        ('L', 'Lunes'),
        ('M', 'Martes'),
        ('MI', 'Miércoles'),
        ('J', 'Jueves'),
        ('V', 'Viernes'),
        ('S', 'Sábado'),
        ('D', 'Domingo'),
    ]
    TURNOS_CHOICES = [
        ('M', 'Matutino'),
        ('V', 'Vespertino'),
        ('N', 'Nocturno'),
    ]
    dia = models.CharField(max_length=2, choices=DIAS_CHOICES, default='L')
    turno = models.CharField(max_length=2, choices=TURNOS_CHOICES, blank=True, null=True)
    imagen = models.ImageField('Foto de platillo', upload_to='img_recetas', blank=True, null=True, validators=[imagen_validador])

    def __str__(self):
        return f"{self.nombre}-{self.descripcion}-{self.imagen}"

class IngredientesRecetas(models.Model):
    ingredientes = models.ForeignKey(
        TipoInsumo,
        on_delete=models.CASCADE,
        blank=True,
        null=True
    )
    receta = models.ForeignKey(
        Receta,
        on_delete=models.CASCADE,
        blank=True,
        null=True
    )
    cantidad = models.DecimalField(max_digits=10, decimal_places=2)

    class Meta:
        db_table = 'receta_receta_ingredientes'
    def __str__(self):
        return f"{self.receta.nombre} - {self.ingredientes.nombre} - {self.cantidad}"

