from django.db import models

PROVEEDORES = [
    ('', 'Otro'),
    ('1' , 'Proveedor 1'),
    ('2' , 'Dos'),
    ('3' , 'Prov tres'),
    ('4' , '4'),
]

TEMPERATURA = [
    ('', 'Otro'),
    ('Cuatro' , '4 C'),
    ('MenosDieciocho' , '-18 C'),
]

ESTADO = [
    ('B', 'Bueno'),
    ('M', 'Malo'),
    ('NA', 'No aplica'),
]

RESULTADO = [
    ('A', 'Aceptado'),
    ('R', 'Rechazado'),
    ('NA', 'No aplica'),
]


class Producto(models.Model):
    proveedor = models.CharField(max_length=60, choices=PROVEEDORES)
    producto = models.CharField(max_length=60)
    cantidad = models.DecimalField(max_digits=10, decimal_places=0)
    cantidad_default = models.DecimalField(default=1, max_digits=10, decimal_places=0)
    temperatura = models.CharField(max_length=60, choices=TEMPERATURA)
    color = models.CharField(max_length=60, choices=ESTADO)
    olor = models.CharField(max_length=60, choices=ESTADO)
    aspecto = models.CharField(max_length=60, choices=ESTADO)
    empaque = models.CharField(max_length=60, choices=ESTADO)
    resultado = models.CharField(max_length=60, choices=RESULTADO)
    nolote = models.CharField(max_length=80, verbose_name='Número de Lote')
    caducidad = models.DateField(blank=True, null=True, verbose_name='Fecha de Caducidad')
    
    def __str__(self):
        return self.producto


class Recepcion(models.Model):
    dia = models.DateField(blank=True, null=True)
    hora = models.TimeField('Hora')
    responsable = models.CharField(max_length=60)
#    ingredientes = models.ManyToManyField(TipoInsumo,through='IngredientesRecetas',blank=True)
    #receta = models.ManyToManyField(Producto)


class ProductosRecepciones(models.Model):
    productos = models.ForeignKey(
        Producto,
        on_delete=models.CASCADE,
        blank=True,
        null=True
    )

    recepcion = models.ForeignKey(
        Recepcion,
        on_delete=models.CASCADE,
        blank=True,
        null=True,
        related_name='productos_recepciones'
    )

    # cantidad = models.DecimalField(max_digits=10, decimal_places=2)

    class Meta:
        db_table = 'productos_recepciones_recepcion'

    def __str__(self):
        return f"{self.recepcion.responsable} - {self.productos.producto}"

