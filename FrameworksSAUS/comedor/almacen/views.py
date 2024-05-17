import os
from django.conf import settings
from django.shortcuts import get_object_or_404
from django.urls import reverse, reverse_lazy
from django.core.paginator import Paginator
from django.shortcuts import redirect, render
from .forms import SeleccionInsumosForm, SeleccionInsumosLimpiezaForm
from django.http import HttpResponse
# from reportlab.pdfgen import canvas
from io import BytesIO
from django.template.loader import render_to_string
from weasyprint import HTML
from django.views.generic import (
    TemplateView,
    ListView,
    CreateView,
    UpdateView,
    DeleteView,
)

from django.contrib.auth.mixins import LoginRequiredMixin
from django_weasyprint import WeasyTemplateResponseMixin
from django.http import HttpResponse
from django.template.loader import get_template
from django.utils import timezone
from io import BytesIO

from .models import TipoInsumo, Insumo, TipoInsumoLimpieza, InsumoLimpieza
from .forms import (
    FormTipoInsumo,
    FiltrosTipoInsumo,
    FormTipoIngredienteEditar,
    FormTipoInsumoLimpieza,
    FormInsumoLimpieza,
    FormInsumo,
    FiltrosInsumo,
    FormInsumoEditar,
    FormTipoInsumoLimpiezaEditar,
    FiltrosTipoInsumoLimpieza,
    FiltrosInsumoLimpieza,
    FormInsumoLimpiezaEditar,
)

###################################################### TIPO INSUMO ######################################################
class ListTipoInsumos(ListView):
    paginate_by = 1000
    model = TipoInsumo
    template_name = 'tipo_insumo/tipo_insumo_list.html'
    extra_context = {'form': FiltrosTipoInsumo}

class NuevoTipoInsumo(CreateView):
    model = TipoInsumo
    form_class = FormTipoInsumo
    template_name = 'tipo_insumo/tipo_insumo_form.html'
    success_url = reverse_lazy('lista_tipo_insumo')
    extra_context = {'accion': 'Nueva'}

class EditarTipoInsumo(UpdateView):
    model = TipoInsumo
    form_class = FormTipoIngredienteEditar
    template_name = 'tipo_insumo/tipo_insumo_form.html'
    extra_context = {'accion': 'Editar'}
    success_url = reverse_lazy('lista_tipo_insumo')

class EliminarTipoInsumo(DeleteView):
    model = TipoInsumo
    template_name = 'tipo_insumo/tipoinsumo_confirm_delete.html'
    success_url = reverse_lazy('lista_tipo_insumo')

def buscar_tipo(request):
    tipo_insumo = TipoInsumo.objects.all().order_by('nombre')

    if request.method == 'POST':
        form = FiltrosTipoInsumo(request.POST)
        if form.is_valid():
            nombre = form.cleaned_data.get('nombre')
            unidad_medida = form.cleaned_data.get('unidad_medida')

            if nombre:
                tipo_insumo = tipo_insumo.filter(nombre__icontains=nombre)
            if unidad_medida:
                tipo_insumo = tipo_insumo.filter(unidad_medida=unidad_medida)

    else:
        form = FiltrosTipoInsumo()

    paginator = Paginator(tipo_insumo, 4)
    page_number = request.GET.get("page")
    page_obj = paginator.get_page(page_number)
    context = {
        'object_list': page_obj,
        'page_obj': page_obj,
        'form': form
    } 
    return render(request, 'tipo_insumo/tipo_insumo_list.html', context)

def eliminar_tipos(request):
    id_list = request.POST.getlist('pk_list[]')

    if id_list:
        for pk in id_list:
            try:
                tipo_insumo = get_object_or_404(TipoInsumo, pk=pk)
                tipo_insumo.delete()
            except TipoInsumo.DoesNotExist:
                pass

    return redirect('lista_tipo_insumo')

###################################################### TIPO INSUMO LIMPIEZA ######################################################
class ListTipoInsumosLimpieza(ListView):
    paginate_by = 100
    model = TipoInsumoLimpieza
    template_name = 'tipo_insumo_limpieza/tipo_insumo_limpieza_list.html'
    extra_context = {'form': FiltrosTipoInsumoLimpieza}  # ¿Este formulario es necesario aquí?

class NuevoTipoInsumoLimpieza(CreateView):
    model = TipoInsumoLimpieza
    form_class = FormTipoInsumoLimpieza
    template_name = 'tipo_insumo_limpieza/tipo_insumo_limpieza_form.html'
    success_url = reverse_lazy('lista_tipo_insumo_limpieza')
    extra_context = {'accion': 'Nuevo'}

class EditarTipoInsumoLimpieza(UpdateView):
    model = TipoInsumoLimpieza
    form_class = FormTipoInsumoLimpiezaEditar
    template_name = 'tipo_insumo_limpieza/tipo_insumo_limpieza_form.html'
    extra_context = {'accion': 'Editar'}

    def form_valid(self, form):
        return super().form_valid(form)

    def get_success_url(self):
        return reverse('lista_tipo_insumo_limpieza')

class EliminarTipoInsumoLimpieza(DeleteView):
    model = TipoInsumoLimpieza
    template_name = 'tipo_insumo_limpieza/tipoinsumo_limpieza_confirm_delete.html'
    success_url = reverse_lazy('lista_tipo_insumo_limpieza')

def buscar_tipo_limpieza(request):
    tipo_insumo_limpieza = TipoInsumoLimpieza.objects.all().order_by('nombre')

    if request.method == 'POST':
        form = FiltrosTipoInsumoLimpieza(request.POST)
        if form.is_valid():
            nombre = form.cleaned_data.get('nombre')
            unidad_medida = form.cleaned_data.get('unidad_medida')

            if nombre:
                tipo_insumo_limpieza = tipo_insumo_limpieza.filter(nombre__icontains=nombre)
            if unidad_medida:
                tipo_insumo_limpieza = tipo_insumo_limpieza.filter(unidad_medida=unidad_medida)

    else:
        form = FiltrosTipoInsumo()

    paginator = Paginator(tipo_insumo_limpieza, 4)
    page_number = request.GET.get("page")
    page_obj = paginator.get_page(page_number)
    context = {
        'object_list': page_obj,
        'page_obj': page_obj,
        'form': form
    } 
    return render(request, 'tipo_insumo_limpieza/tipo_insumo_limpieza_list.html', context)

def eliminar_tipos_limpieza(request):
    id_list = request.POST.getlist('pk_list[]')

    if id_list:
        for pk in id_list:
            try:
                tipo_insumo_limpieza = get_object_or_404(TipoInsumoLimpieza, pk=pk)
                tipo_insumo_limpieza.delete()
            except TipoInsumoLimpieza.DoesNotExist:
                pass

    return redirect('lista_tipo_insumo_limpieza')

###################################################### INSUMO ######################################################
class ListInsumos(ListView):
    paginate_by = 100
    model = Insumo
    template_name = 'insumo/insumo_list.html'
    extra_context = {'form': FiltrosInsumo}

class NuevoInsumo(CreateView):
    model = Insumo
    form_class = FormInsumo
    template_name = 'insumo/insumo_form.html'
    success_url = reverse_lazy('lista_insumo')
    extra_context = {'accion': 'Nueva'}

class EditarInsumo(UpdateView):
    model = Insumo
    form_class = FormInsumoEditar
    template_name = 'insumo/insumo_form.html'
    extra_context = {'accion': 'Editar'}
    success_url = reverse_lazy('lista_insumo')

class EliminarInsumo(DeleteView):
    model = Insumo
    template_name = 'insumo/insumo_confirm_delete.html'
    success_url = reverse_lazy('lista_insumo')

def buscar_insumo(request):
    insumos = Insumo.objects.all().order_by('nombre')

    if request.method == 'POST':
        form = FiltrosInsumo(request.POST)
        if form.is_valid():
            nombre = form.cleaned_data.get('nombre')
            codigo = form.cleaned_data.get('codigo')
            cantidad = form.cleaned_data.get('cantidad')
            numero_lote = form.cleaned_data.get('numero_lote')
            proveedor = form.cleaned_data.get('proveedor')
            tipo = form.cleaned_data.get('tipo')

            if nombre:
                insumos = insumos.filter(nombre__icontains=nombre)
            if codigo:
                insumos = insumos.filter(codigo__icontains=codigo)
            if cantidad:
                insumos = insumos.filter(cantidad__icontains=cantidad)
            if numero_lote:
                insumos = insumos.filter(numero_lote__icontains=numero_lote)
            if proveedor:
                insumos = insumos.filter(proveedor__icontains=proveedor)
            if tipo:
                insumos = insumos.filter(tipo=tipo)

    else:
        form = FiltrosInsumo()

    paginator = Paginator(insumos, 4)
    page_number = request.GET.get("page")
    page_obj = paginator.get_page(page_number)
    context = {
        'object_list': page_obj,
        'page_obj': page_obj,
        'form': form
    } 
    return render(request, 'insumo/insumo_list.html', context)

def buscar_insumo_por_tipo(request, tipo_insumo_id):
    tipo_insumo = TipoInsumo.objects.get(pk=tipo_insumo_id)
    insumos = Insumo.objects.filter(tipo=tipo_insumo)

    paginator = Paginator(insumos, 4)
    page_number = request.GET.get("page")
    page_obj = paginator.get_page(page_number)
    context = {
        'object_list': page_obj,
        'page_obj': page_obj,
        'form': FiltrosInsumo()  # Se crea una instancia vacía del formulario de filtros
    } 
    return render(request, 'insumo/insumo_list.html', context)

def eliminar_insumos(request):
    id_list = request.POST.getlist('pk_list[]')

    if id_list:
        for pk in id_list:
            try:
                insumo = get_object_or_404(Insumo, pk=pk)
                insumo.delete()
            except Insumo.DoesNotExist:
                pass

    return redirect('lista_insumo')

###################################################### INSUMO LIMPIEZA ######################################################
class ListInsumosLimpieza(ListView):
    paginate_by = 100
    model = InsumoLimpieza
    template_name = 'insumo_limpieza/insumo_limpieza_list.html'
    extra_context = {'form': FiltrosInsumoLimpieza}

class NuevoInsumoLimpieza(CreateView):
    model = InsumoLimpieza
    form_class = FormInsumoLimpieza
    template_name = 'insumo_limpieza/insumo_limpieza_form.html'
    success_url = reverse_lazy('lista_insumo_limpieza')
    extra_context = {'accion': 'Nuevo'}

class EditarInsumoLimpieza(UpdateView):
    model = InsumoLimpieza
    form_class = FormInsumoLimpiezaEditar
    template_name = 'insumo_limpieza/insumo_limpieza_form.html'
    extra_context = {'accion': 'Editar'}
    success_url = reverse_lazy('lista_insumo_limpieza')

class EliminarInsumoLimpieza(DeleteView):
    model = InsumoLimpieza
    template_name = 'insumo_limpieza/insumo_limpieza_confirm_delete.html'
    success_url = reverse_lazy('lista_insumo_limpieza')

def buscar_insumo_limpieza(request):
    insumos_limpieza = InsumoLimpieza.objects.all().order_by('tipo_insumo_limpieza__nombre')

    if request.method == 'POST':
        form = FiltrosInsumoLimpieza(request.POST)
        if form.is_valid():
            tipo_insumo_limpieza = form.cleaned_data.get('tipo_insumo_limpieza')
            cantidad = form.cleaned_data.get('cantidad')

            if tipo_insumo_limpieza:
                insumos_limpieza = insumos_limpieza.filter(tipo_insumo_limpieza=tipo_insumo_limpieza)
            if cantidad:
                insumos_limpieza = insumos_limpieza.filter(cantidad__icontains=cantidad)

    else:
        form = FiltrosInsumoLimpieza()

    paginator = Paginator(insumos_limpieza, 4)
    page_number = request.GET.get("page")
    page_obj = paginator.get_page(page_number)
    context = {
        'object_list': page_obj,
        'page_obj': page_obj,
        'form': form
    } 
    return render(request, 'insumo_limpieza/insumo_limpieza_list.html', context)

def buscar_insumo_limpieza_por_tipo(request, tipo_insumo_id):
    tipo_insumo_limpieza = TipoInsumoLimpieza.objects.get(pk=tipo_insumo_id)
    insumos = InsumoLimpieza.objects.filter(tipo_insumo_limpieza=tipo_insumo_limpieza)

    paginator = Paginator(insumos, 4)
    page_number = request.GET.get("page")
    page_obj = paginator.get_page(page_number)
    context = {
        'object_list': page_obj,
        'page_obj': page_obj,
        'form': FiltrosInsumoLimpieza()  # Utiliza el formulario correspondiente para insumos de limpieza
    } 
    return render(request, 'insumo_limpieza/insumo_limpieza_list.html', context)


def eliminar_insumos_limpieza(request):
    id_list = request.POST.getlist('pk_list[]')

    if id_list:
        for pk in id_list:
            try:
                insumo_limpieza = get_object_or_404(InsumoLimpieza, pk=pk)
                insumo_limpieza.delete()
            except InsumoLimpieza.DoesNotExist:
                pass

    return redirect('lista_insumo_limpieza')


####################################################### PDF INSUMOS #################################################################
class Seleccion_insumos(ListView):
    model = Insumo
    template_name = 'generar_pdf/seleccion_insumos.html'
    extra_context = {'form': SeleccionInsumosForm}

def obtener_detalles_insumos(ids_insumos_seleccionados, cantidades_a_pedir):
    detalles_insumos = []

    for id_insumo in ids_insumos_seleccionados:
        try:
            insumo = Insumo.objects.get(pk=id_insumo)
            cantidad_a_pedir = cantidades_a_pedir.get(f'cantidad_a_pedir_{id_insumo}', 0)
            detalle_insumo = {
                'nombre': insumo.nombre,
                'cantidad': insumo.cantidad,
                'cantidad_pedir': cantidad_a_pedir,
                'unidad_medida': insumo.tipo_insumo.unidad,
            }
            detalles_insumos.append(detalle_insumo)
        except Insumo.DoesNotExist:
            pass

    return detalles_insumos

def generar_reporte_pdf(request):
    if request.method == 'POST':
        # Recuperar los insumos seleccionados y las cantidades a pedir del formulario
        insumos_seleccionados = request.POST.getlist('pk_list[]')
        cantidades_a_pedir = request.POST.dict()

        # Obtener detalles de los insumos seleccionados (esto dependerá de tu modelo)
        detalles_insumos = obtener_detalles_insumos(insumos_seleccionados, cantidades_a_pedir)

        # Obtener la fecha actual
        fecha_actual = timezone.now()

        # Renderizar el HTML desde una plantilla Django
        template_path = 'insumo/insumo_pdf.html'
        context = {'detalles_insumos': detalles_insumos, 'fecha_actual': fecha_actual.strftime('%d/%m/%Y')}
        template = get_template(template_path)
        html_string = template.render(context)

        # Crear un objeto BytesIO para almacenar el PDF
        buffer = BytesIO()

        # Crear el PDF desde el HTML usando WeasyPrint
        HTML(string=html_string).write_pdf(buffer)

        # Obtener el directorio de medios
        media_root = settings.MEDIA_ROOT

        # Crear el nombre del archivo PDF
        pdf_filename = f'reporte_insumos_{fecha_actual.strftime("%Y-%m-%d-%H%M%S")}.pdf'

        # Crear la ruta completa del archivo PDF
        pdf_path = os.path.join(media_root, 'pdf_reports', pdf_filename)

        # Crear la carpeta de pdf_reports si no existe
        os.makedirs(os.path.join(media_root, 'pdf_reports'), exist_ok=True)

        # Guardar el PDF en la carpeta
        with open(pdf_path, 'wb') as pdf_file:
            pdf_file.write(buffer.getvalue())

        # Leer el contenido del PDF para enviarlo como respuesta
        buffer.seek(0)
        pdf_content = buffer.read()

        # Establecer el tipo de respuesta como un PDF y devolverlo directamente
        response = HttpResponse(pdf_content, content_type='application/pdf')
        response['Content-Disposition'] = 'filename=reporte_insumos.pdf'

        return response

    # Manejar el caso donde la solicitud no es POST según tus necesidades
    return HttpResponse("Esta vista solo responde a solicitudes POST")

####################################################### PDF INSUMOS LIMPIEZA #################################################################
class SeleccionInsumosLimpieza(ListView):
    model = InsumoLimpieza
    template_name = 'generar_pdf/seleccion_insumos_limpieza.html'
    extra_context = {'form': SeleccionInsumosLimpiezaForm}

def obtener_detalles_insumos_limpieza(ids_insumos_seleccionados, cantidades_a_pedir):
    detalles_insumos = []

    for id_insumo in ids_insumos_seleccionados:
        # Agrega una verificación para asegurarte de que id_insumo sea un número válido
        if id_insumo:
            try:
                insumo_limpieza = InsumoLimpieza.objects.get(pk=id_insumo)
                cantidad_a_pedir = cantidades_a_pedir.get(f'cantidad_a_pedir_{id_insumo}', 0)
                detalle_insumo = {
                    'nombre': insumo_limpieza.tipo_insumo_limpieza.nombre,  # Corregido aquí
                    'cantidad': insumo_limpieza.cantidad,
                    'cantidad_pedir': cantidad_a_pedir,
                }
                detalles_insumos.append(detalle_insumo)
            except InsumoLimpieza.DoesNotExist:  # Corregido aquí
                pass

    return detalles_insumos

def generar_reporte_pdf_limpieza(request):
    if request.method == 'POST':
        # Recuperar los insumos seleccionados y las cantidades a pedir del formulario
        insumos_seleccionados = request.POST.getlist('pk_list[]')
        cantidades_a_pedir = request.POST.dict()

        # Obtener detalles de los insumos seleccionados (Insumos de Limpieza)
        detalles_insumos_limpieza = obtener_detalles_insumos_limpieza(insumos_seleccionados, cantidades_a_pedir)

        # Obtener la fecha actual
        fecha_actual = timezone.now()

        # Renderizar el HTML desde una plantilla Django
        template_path = 'insumo_limpieza/insumo_pdf_limpieza.html'
        context = {'detalles_insumos_limpieza': detalles_insumos_limpieza, 'fecha_actual': fecha_actual.strftime('%d/%m/%Y')}
        template = get_template(template_path)
        html_string = template.render(context)

        # Crear un objeto BytesIO para almacenar el PDF
        buffer = BytesIO()

        # Crear el PDF desde el HTML usando WeasyPrint
        HTML(string=html_string).write_pdf(buffer)

        # Obtener el directorio de medios
        media_root = settings.MEDIA_ROOT

        # Crear el nombre del archivo PDF
        pdf_filename = f'reporte_insumos_limpieza_{fecha_actual.strftime("%Y-%m-%d-%H%M%S")}.pdf'

        # Crear la ruta completa del archivo PDF
        pdf_path = os.path.join(media_root, 'pdf_reports', pdf_filename)

        # Crear la carpeta de pdf_reports si no existe
        os.makedirs(os.path.join(media_root, 'pdf_reports'), exist_ok=True)

        # Guardar el PDF en la carpeta
        with open(pdf_path, 'wb') as pdf_file:
            pdf_file.write(buffer.getvalue())

        # Leer el contenido del PDF para enviarlo como respuesta
        buffer.seek(0)
        pdf_content = buffer.read()

        # Establecer el tipo de respuesta como un PDF y devolverlo directamente
        response = HttpResponse(pdf_content, content_type='application/pdf')
        response['Content-Disposition'] = f'filename={pdf_filename}'

        return response

    # Manejar el caso donde la solicitud no es POST según tus necesidades
    return HttpResponse("Esta vista solo responde a solicitudes POST")