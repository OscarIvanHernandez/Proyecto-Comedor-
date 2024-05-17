from django.urls import reverse_lazy
from django.shortcuts import redirect, render
from django.views.generic import TemplateView
from django.views.generic import ListView, CreateView, UpdateView, DeleteView, DetailView
from django.core.paginator import Paginator
from django.contrib.auth.mixins import LoginRequiredMixin
from .models import Receta, TipoInsumo
from .forms import FormReceta, FormRecetaEditar, FiltrosReceta, IngredientesRecetasForm, FormSetIngredientesRecetas
from datetime import date, timedelta



class Bienvenida(TemplateView):
    template_name = 'home.html'

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        user = self.request.user
        grupos_usuario = user.groups.values_list('name', flat=True)
        context['grupos_usuario'] = grupos_usuario
        return context
    

class ListRecetas(LoginRequiredMixin, ListView):
    paginate_by = 100
    model = Receta
    extra_context = {'form': FiltrosReceta}

class RecetaDetailView(LoginRequiredMixin, DetailView):
    model = Receta
    template_name = 'recetas/receta_detail.html'

class NuevaReceta(LoginRequiredMixin, CreateView):
    model = Receta
    form_class = FormReceta
    ingredientes_disponibles = TipoInsumo.objects.all()
    template_name = 'recetas/receta_form.html'
    success_url = reverse_lazy('lista_recetas')
    extra_context = {'accion': 'Nueva', 'ingredientes_disponibles': ingredientes_disponibles}

class EditarReceta(LoginRequiredMixin, UpdateView):
    model = Receta
    form_class = FormRecetaEditar
    extra_context = {'accion': 'Editar'}
    success_url = reverse_lazy('lista_recetas')

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        if self.request.POST:
            context['formset_ingredientes'] = FormSetIngredientesRecetas(self.request.POST, instance=self.object)
        else:
            context['formset_ingredientes'] = FormSetIngredientesRecetas(instance=self.object)
        return context

    def form_valid(self, form):
        context = self.get_context_data()
        formset_ingredientes = context['formset_ingredientes']
        if formset_ingredientes.is_valid():
            self.object = form.save()
            formset_ingredientes.instance = self.object
            formset_ingredientes.save()
            return super().form_valid(form)
        else:
            return self.render_to_response(self.get_context_data(form=form, formset_ingredientes=formset_ingredientes))

class EliminarReceta(LoginRequiredMixin, DeleteView):
    model = Receta
    success_url = reverse_lazy('lista_recetas')


def menu_semanal(request):
    # Obtener las recetas para la semana actual 
    #today = date.today()
    #start_of_week = today - timedelta(days=today.weekday())
    #end_of_week = start_of_week + timedelta(days=6)
    #recetas_semana = Receta.objects.filter(fecha_creacion__range=[start_of_week, end_of_week])
    
    today = date.today()
    # Obtener las recetas para el día actual
    #recetas = Receta.objects.filter(dia=today.strftime('%A'))
    
    
    recetas_semana = Receta.objects.all()

    return render(request, 'recetas/menu_semanal_detail.html', {'recetas_semana': recetas_semana})

    
def buscar_receta(request):
    recetas = Receta.objects.all().order_by('nombre')

    if request.method == 'POST':

        form = FiltrosReceta(request.POST)
        nombre = request.POST.get('nombre', None)
        hora = request.POST.get('hora', None)
        minuto = request.POST.get('minuto', None)

        if nombre:
            recetas = recetas.filter(nombre__contains=nombre)
            recetas = recetas.filter(nombre__icontains=nombre)
        if hora:
            recetas = recetas.filter(hora=hora)
        if minuto:
            recetas = recetas.filter(minuto=minuto)

    else:
        form = FiltrosReceta()

    paginator = Paginator(recetas, 100)  # Show 25 contacts per page.
    page_number = request.POST.get("page")
    page_obj = paginator.get_page(page_number)
    context = {
        'object_list': page_obj,
        'page_obj': page_obj,
        'form': form
    } 
    return render(request, 'recetas/receta_list.html', context)


def eliminar_todas(request):
    id_list = request.POST.getlist('pk_list[]')

    if id_list:
        for pk in id_list:
            try:
                receta = Receta.objects.get(pk=pk)
                receta.delete()
            except Receta.DoesNotExist:
                pass

    return redirect('lista_recetas')
