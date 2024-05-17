from django.db import models

GRUPOALIMENTICIO = [
    ('', '-------------'),
    ('Ve' , 'Verduras'),
    ('Fr' , 'Frutas'),
    ('CSG' , 'Cereales sin grada'),
    ('CCG' , 'Cereales con grasa'),
    ('Lr' , 'Leguminosas'),
    ('AOAMB' , 'Alimentos de origen animal muy bajo aporte de grasas'),
    ('AOAB' , 'Alimentos de origen animal bajo aporte de grasas'),
    ('AOAM' , 'Alimentos de origen animal moderado aporte de grasas'),
    ('AOAA' , 'Alimentos de origen animal alto aporte de grasas'),
    ('LD' , 'Leche descremada'),
    ('LS' , 'Leche semidescremada'),
    ('LE' , 'Leche entera'),
    ('LC' , 'Leche con azucar'),
    ('AG' , 'Acaeites y grasas'),
    ('AGP' , 'Aceites y grasas con proteínas'),
    ('ASG' , 'Azúcares sin grasa'),
    ('ACG' , 'Azúcares con grasa'),
    ('ALE' , 'Alimentos libres en energía	'),
    ('BA' , 'Bebidas alcoholicas'),
    ('PY' , 'Productos yakult '),
]

UNIDADMEDIDA = [
    ('' , '------------'),
    ('mig', "μg"),
    ('migre', "μg RE"),
    ('g', 'g'),
    ('taza' , 'taza'),
    ('pieza' , 'pieza'),
    ('frasco' , 'frasco'),
    ('lata' , 'lata '),
    ('cucharada' , 'cucharada'),
    ('cucharadita' , 'cuchcomoaradita'),
    ('galleta' , 'galleta'),
    ('filete' , 'filete'),
    ('orejon' , 'orejon'),
    ('rebanada' , 'rebanada'),
    ('gramos' , 'gramos'),

]

class TipoInsumo(models.Model):
    nombre = models.CharField(max_length=50)
    #unidad_medida = models.CharField(max_length=50) #posible atributo a eliminar
    #atributos del libro (definir opciones)
    grupo_alimenticio = models.CharField(max_length=60, choices=GRUPOALIMENTICIO)
    cantidad_sugerida = models.CharField(max_length=5)
    unidad = models.CharField(max_length=20, choices=UNIDADMEDIDA)
    peso_bruto_redondeado = models.DecimalField(max_digits=5, decimal_places=0)
    peso_neto = models.DecimalField(max_digits=5, decimal_places=0)
    energia = models.DecimalField(max_digits=5, decimal_places=2, default=0)
    proteina = models.DecimalField(max_digits=5, decimal_places=2, default=0)
    lipidos = models.DecimalField(max_digits=5, decimal_places=2, default=0)
    hidratos_de_carbono = models.DecimalField(max_digits=5, decimal_places=2, default=0)
    fibra = models.DecimalField(max_digits=5, decimal_places=2, default=0)
    vitamina_a = models.DecimalField(max_digits=5, decimal_places=2, default=0)
    acido_ascorbico = models.DecimalField(max_digits=5, decimal_places=2, default=0)
    acido_folico = models.DecimalField(max_digits=5, decimal_places=2, default=0)
    hierro_no_hem = models.DecimalField(max_digits=5, decimal_places=2, default=0)
    potasio = models.DecimalField(max_digits=5, decimal_places=2, default=0)
    colesterol = models.DecimalField(max_digits=5, decimal_places=2, default=0)
    calcio = models.DecimalField(max_digits=5, decimal_places=2, default=0)
    hierro = models.DecimalField(max_digits=5, decimal_places=2, default=0)
    selenio = models.DecimalField(max_digits=5, decimal_places=2, default=0)
    sodio = models.DecimalField(max_digits=5, decimal_places=2, default=0)
    ag_saturados = models.DecimalField(max_digits=5, decimal_places=2, default=0)
    ag_monosaturados = models.DecimalField(max_digits=5, decimal_places=2, default=0)
    ag_poliinsaturados = models.DecimalField(max_digits=5, decimal_places=2, default=0)
    fosforo = models.DecimalField(max_digits=5, decimal_places=2, default=0)
    azucar_por_equivalente = models.DecimalField(max_digits=5, decimal_places=2, default=0)
    indice_glicemico = models.DecimalField(max_digits=5, decimal_places=2, default=0)
    carga_glicemica = models.DecimalField(max_digits=5, decimal_places=2, default=0)
    etanol = models.DecimalField(max_digits=5, decimal_places=2, default=0)
    costo = models.DecimalField(max_digits=9, decimal_places=2, default=0)
    
    def __str__(self):
        return self.nombre

class Insumo(models.Model):
    tipo_insumo = models.ForeignKey("TipoInsumo", on_delete=models.CASCADE)
    nombre = models.CharField(max_length=100, null=True)
    #codigo = models.CharField(max_length=20, unique=True)
    cantidad = models.DecimalField(max_digits=10, decimal_places=0)
    numero_lote = models.CharField(max_length=20, blank=True, null=True)
    fecha_caducidad = models.DateField(blank=True, null=True)
    proveedor = models.CharField(max_length=100)
    tipo = models.ForeignKey(TipoInsumo, on_delete=models.SET_NULL, null=True, related_name='insumos')

    def __str__(self):
        return self.nombre
    
class TipoInsumoLimpieza(models.Model):
    nombre = models.CharField(max_length=50)
    limite = models.SmallIntegerField(default=1)

    def __str__(self):
        return self.nombre

class InsumoLimpieza(models.Model):
    tipo_insumo_limpieza = models.ForeignKey("TipoInsumoLimpieza", on_delete=models.CASCADE)
    cantidad = models.DecimalField(max_digits=5, decimal_places=0)

    def __str__(self):
        return self.nombre
