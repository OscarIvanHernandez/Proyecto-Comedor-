from datetime import date
from django.http import JsonResponse
from django.shortcuts import redirect, render
from django.urls import reverse_lazy
from django.views.generic import ListView, CreateView, UpdateView, DeleteView, DetailView
from django.contrib.auth.mixins import LoginRequiredMixin
from .models import Recepcion, Producto
from almacen.models import Insumo
from .forms import FiltrosRecepcion, FormRecepcionEditar, FormProducto, FormRecepcion, FiltrosProducto
from django.core.paginator import Paginator

def lista_unidades_academicas(request):
    print(Recepcion.objects.all())
    context = {'unidades': Recepcion.objects.all()}
    return render(request, 'recepcion/lista_unidades.html', context)

class ListRecepciones(LoginRequiredMixin, ListView):
    paginate_by = 100
    model = Recepcion
    extra_context = {'form': FiltrosRecepcion}


class RecepcionDetailView(LoginRequiredMixin, DetailView):
    model = Recepcion
    template_name = 'recepcion/recepcion_detail.html'


class NuevaRecepcion(LoginRequiredMixin, CreateView):
    model = Recepcion
    form_class = FormRecepcion
    productos_disponibles = Insumo.objects.all()
    template_name = 'recepcion/recepcion_form.html'
    success_url = reverse_lazy('lista_recepciones')
    extra_context = {'accion': 'Nueva', 'productos_disponibles': productos_disponibles}

class NuevoProducto(LoginRequiredMixin, CreateView):
    model = Recepcion
    form_class = FormRecepcion
    productos_disponibles = Insumo.objects.all()
    template_name = 'recepcion/recepcion_form.html'
    success_url = reverse_lazy('lista_recepciones')
    extra_context = {'accion': 'Nueva', 'productos_disponibles': productos_disponibles}

class EditarRecepcion(LoginRequiredMixin, UpdateView):
    model = Recepcion
    form_class = FormRecepcionEditar
    extra_context = {'accion': 'Editar'}
    success_url = reverse_lazy('lista_recepciones')


class EliminarRecepcion(LoginRequiredMixin, DeleteView):
    model = Recepcion
    success_url = reverse_lazy('lista_recepciones')


def buscar_recepcion(request):
    recepcion = Recepcion.objects.all().order_by('responsable')

    if request.method == 'POST':

        form = FiltrosRecepcion(request.POST)
        responsable = request.POST.get('responsable', None)
        hora = request.POST.get('hora', None)
        dia = request.POST.get('dia', None)

        if responsable:
            recepcion = recepcion.filter(responsable__contains=responsable)
            recepcion = recepcion.filter(responsable__icontains=responsable)
        if hora:
            recepcion = recepcion.filter(hora=hora)
        if dia:
            recepcion = recepcion.filter(dia=dia)

    else:
        form = FiltrosRecepcion()

    paginator = Paginator(recepcion, 100)  # Show 25 contacts per page.
    page_number = request.POST.get("page")
    page_obj = paginator.get_page(page_number)
    context = {
        #'object_list': page_obj,
        'page_obj': page_obj,
        'form': form
    } 
    print(context)
    return render(request, 'recepcion/recepcion_list.html', context)


def eliminar_todas(request):
    id_list = request.POST.getlist('pk_list[]')

    if id_list:
        for pk in id_list:
            try:
                receta = Recepcion.objects.get(pk=pk)
                receta.delete()
            except Recepcion.DoesNotExist:
                pass

    return redirect('lista_recepciones')


def recepciones(request):
    # Obtener las recetas para la semana actual 
    #today = date.today()
    #start_of_week = today - timedelta(days=today.weekday())
    #end_of_week = start_of_week + timedelta(days=6)
    #recetas_semana = Receta.objects.filter(fecha_creacion__range=[start_of_week, end_of_week])
    
    today = date.today()
    # Obtener las recetas para el día actual
    #recetas = Receta.objects.filter(dia=today.strftime('%A'))
    
    
    recepciones_semana = Recepcion.objects.all()

    return render(request, 'recepciones/recepciones_detail.html', {'recepciones_semana': recepciones_semana})
