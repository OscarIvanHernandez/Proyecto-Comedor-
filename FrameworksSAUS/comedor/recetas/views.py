from collections import defaultdict
from django.db import transaction
from django.http import JsonResponse
from django.urls import reverse_lazy
from django.shortcuts import redirect, render
from django.views.generic import (
    TemplateView, ListView, CreateView, UpdateView, DeleteView, DetailView)
from django.core.paginator import Paginator
from django.contrib.auth.mixins import LoginRequiredMixin
from .models import Receta, TipoInsumo, CatalogoMenu, MenuSemanal, IngredientesRecetas
from .forms import (
    FormReceta, FormRecetaEditar, FiltrosReceta, 
    FormAsociarMenu, FormAsociarReceta, 
    FormCatalogoMenu, FormMenuSemanal,
)

def page_developer_team(request):
    """Vista que muestra los integrantes del equipo de desarrolladores iniciales."""
    return render(request, '')

class Bienvenida(TemplateView):
    """Vista de bienvenida que muestra el grupo del usuario en el contexto."""
    template_name = 'home.html'

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        user = self.request.user
        grupos_usuario = user.groups.values_list('name', flat=True)
        context['grupos_usuario'] = grupos_usuario
        return context


class ListRecetas(LoginRequiredMixin, ListView):
    """Vista que muestra una lista paginada de recetas."""
    paginate_by = 100
    model = Receta
    extra_context = {'form': FiltrosReceta}


class RecetaDetailView(LoginRequiredMixin, DetailView):
    """Vista detallada para una receta específica."""
    model = Receta
    template_name = 'recetas/receta_detail.html'

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        # Obtener la receta actual
        receta = self.object
        # Calcular el valor nutricional
        valores_nutricionales = receta.calcular_valor_nutricional()

        # Pasar los valores al contexto
        context['valores_nutricionales'] = valores_nutricionales
        # Obtener los ingredientes relacionados a la receta
        context['ingredientes'] = IngredientesRecetas.objects.filter(receta=self.object)
        return context


"""lass NuevaReceta(LoginRequiredMixin, CreateView):
    ""Vista para crear una nueva receta.""
    model = Receta
    form_class = FormReceta
    template_name = 'recetas/receta_form.html'
    success_url = reverse_lazy('lista_recetas')
    extra_context = {'accion': 'Nueva', 'ingredientes_disponibles': TipoInsumo.objects.all()}

    def form_valid(self, form):
        receta = form.save()  # Guardar la receta inicialmente
        ingredientes_data = self.request.POST.getlist('ingredientes')
        cantidades_data = self.request.POST.getlist('cantidad')
        for insumo_id, cantidad in zip(ingredientes_data, cantidades_data):
            if cantidad:
                IngredientesRecetas.objects.create(receta=receta, ingredientes_id=insumo_id, cantidad=cantidad)
        return super().form_valid(form)"""

class NuevaReceta(LoginRequiredMixin, CreateView):
    """
    Vista para crear una nueva receta, asociándola con insumos (TipoInsumo) y cantidades específicas.
    """
    model = Receta
    form_class = FormReceta
    template_name = 'recetas/receta_form.html'
    success_url = reverse_lazy('lista_recetas')

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        context['accion'] = 'Nueva'
        context['ingredientes_disponibles'] = TipoInsumo.objects.all()  # Todos los insumos disponibles
        return context

    def form_valid(self, form):
        receta = form.save(commit=False)
        receta.save()

        # Obtener las listas de datos
        ingredientes_ids = self.request.POST.getlist('ingredientes[]')
        cantidades = self.request.POST.getlist('cantidad[]')

        #print(f"Ingredientes IDs: {ingredientes_ids}") # Para depuración 
        #print(f"IDs disponibles en la base de datos: {[insumo.id for insumo in TipoInsumo.objects.all()]}") 


        # Crear relaciones en el modelo intermedio
        for insumo_id, cantidad in zip(ingredientes_ids, cantidades):
            if insumo_id and cantidad:  # Validar que ambos datos estén presentes
                print(f"Creando relación: Receta={receta}, Insumo ID={insumo_id}, Cantidad={cantidad}")
                IngredientesRecetas.objects.create(
                    receta_id = receta.id,
                    insumo_id = insumo_id,
                    cantidad = cantidad
                )
        return redirect(self.success_url)
    
class EditarReceta__(LoginRequiredMixin, UpdateView):
    """Vista para editar una receta existente, editar insumos por nombre de insumo."""
    model = Receta
    form_class = FormRecetaEditar
    template_name = 'recetas/receta_form.html'
    success_url = reverse_lazy('lista_recetas')

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        receta = self.get_object()

        # Obtener ingredientes relacionados con la receta
        context['ingredientes_relacionados'] = IngredientesRecetas.objects.filter(receta=receta)
        # Insumos disponibles para nuevos ingredientes
        context['ingredientes_disponibles'] = TipoInsumo.objects.all()

        return context

    def form_valid(self, form):
        receta = form.save(commit=False)
        receta.save()

        #print("Datos enviados (POST):", self.request.POST)

        # Procesar eliminaciones
        eliminar_ingredientes_ids = self.request.POST.getlist('eliminar_ingredientes[]')
        eliminar_ingredientes_ids = [int(id) for id in eliminar_ingredientes_ids if id.isdigit()]
        ingredientes_eliminados_nombres = []

        if eliminar_ingredientes_ids:
            # Obtener los nombres de los insumos eliminados
            ingredientes_eliminados = IngredientesRecetas.objects.filter(id__in=eliminar_ingredientes_ids)
            ingredientes_eliminados_nombres = [ing.insumo.nombre for ing in ingredientes_eliminados]
            # Eliminar los ingredientes
            ingredientes_eliminados.delete()
            #print(f"Insumos eliminados: {ingredientes_eliminados_nombres}")

        # Obtener las listas de datos enviados
        ingredientes_ids = self.request.POST.getlist('ingredientes[]')
        cantidades = self.request.POST.getlist('cantidad[]')

        # Crear pares válidos (excluyendo los eliminados por nombre)
        valid_pairs = [
            (int(ingrediente_id), float(cantidad))
            for ingrediente_id, cantidad in zip(ingredientes_ids, cantidades)
            if ingrediente_id and cantidad and
            TipoInsumo.objects.get(id=ingrediente_id).nombre not in ingredientes_eliminados_nombres
        ]

        # Crear un diccionario con las nuevas cantidades por insumo
        nuevas_cantidades = defaultdict(float)
        for ingrediente_id, cantidad in valid_pairs:
            nuevas_cantidades[ingrediente_id] += cantidad

        # Actualizar o eliminar relaciones existentes
        with transaction.atomic():
            ingredientes_existentes = IngredientesRecetas.objects.filter(receta=receta)
            for ingrediente in ingredientes_existentes:
                if ingrediente.insumo.id in nuevas_cantidades:
                    # Actualizar cantidad
                    ingrediente.cantidad = nuevas_cantidades.pop(ingrediente.insumo.id)
                    ingrediente.save()
                    #print(f"Actualizado: {ingrediente.insumo.nombre}, Cantidad: {ingrediente.cantidad}")
                elif ingrediente.insumo.nombre in ingredientes_eliminados_nombres:
                    # Eliminar relaciones que no están en el formulario
                    ingrediente.delete()
                    #print(f"Eliminado: {ingrediente.insumo.nombre}")

            # Crear nuevas relaciones
            for ingrediente_id, cantidad in nuevas_cantidades.items():
                nuevo_ingrediente = IngredientesRecetas.objects.create(
                    receta=receta,
                    insumo_id=ingrediente_id,
                    cantidad=cantidad
                )
                #print(f"Creado: {nuevo_ingrediente.insumo.nombre}, Cantidad: {nuevo_ingrediente.cantidad}")

        return super().form_valid(form)


class EditarReceta(LoginRequiredMixin, UpdateView):
    """Vista para editar una receta existente."""
    model = Receta
    form_class = FormRecetaEditar
    template_name = 'recetas/receta_form.html'
    success_url = reverse_lazy('lista_recetas')

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        receta = self.get_object()

        # Obtener ingredientes relacionados con la receta
        context['ingredientes_relacionados'] = IngredientesRecetas.objects.filter(receta=receta)
        # Insumos disponibles para nuevos ingredientes
        context['ingredientes_disponibles'] = TipoInsumo.objects.all()

        return context

    def form_valid(self, form):
        receta = form.save(commit=False)
        receta.save()

        #print("Datos enviados (POST):", self.request.POST)

        # Procesar eliminaciones
        eliminar_ingredientes_ids = self.request.POST.getlist('eliminar_ingredientes[]')
        eliminar_ingredientes_ids = [int(id) for id in eliminar_ingredientes_ids if id.isdigit()]

        # Obtener los insumo_id de los ingredientes eliminados antes de eliminarlos
        eliminar_ingredientes_insumo_ids = IngredientesRecetas.objects.filter(id__in=eliminar_ingredientes_ids).values_list('insumo_id', flat=True)
        eliminar_ingredientes_insumo_ids = list(eliminar_ingredientes_insumo_ids)  # Convertir a lista para la comparación

        if eliminar_ingredientes_ids:
            IngredientesRecetas.objects.filter(id__in=eliminar_ingredientes_ids).delete()
            #print(f"Insumos eliminados: {eliminar_ingredientes_ids}")

        # Obtener las listas de datos enviados
        ingredientes_ids = self.request.POST.getlist('ingredientes[]')
        cantidades = self.request.POST.getlist('cantidad[]')

        # Crear pares válidos
        valid_pairs = [
            (int(ingrediente_id), float(cantidad))
            for ingrediente_id, cantidad in zip(ingredientes_ids, cantidades)
            if ingrediente_id and cantidad
        ]

        # Crear un diccionario con las nuevas cantidades por insumo
        nuevas_cantidades = defaultdict(float)
        for ingrediente_id, cantidad in valid_pairs:
            nuevas_cantidades[ingrediente_id] += cantidad

        #print(f"Insumos eliminados (insumo_ids): {eliminar_ingredientes_insumo_ids}")

        # Actualizar o eliminar relaciones existentes
        with transaction.atomic():
            ingredientes_existentes = IngredientesRecetas.objects.filter(receta=receta)
            for ingrediente in ingredientes_existentes:
                if ingrediente.insumo.id in nuevas_cantidades:
                    # Actualizar cantidad
                    ingrediente.cantidad = nuevas_cantidades.pop(ingrediente.insumo.id)
                    ingrediente.save()
                    #print(f"Actualizado: {ingrediente.insumo.nombre}, Cantidad: {ingrediente.cantidad}")
                elif ingrediente.insumo.id in eliminar_ingredientes_insumo_ids:
                    # Eliminar relaciones que están en la lista de eliminación
                    ingrediente.delete()
                    #print(f"Eliminado: {ingrediente.insumo.nombre}")

            # Crear nuevas relaciones para ingredientes no existentes y no eliminados
            for ingrediente_id, cantidad in nuevas_cantidades.items():
                if ingrediente_id not in eliminar_ingredientes_insumo_ids:
                    nuevo_ingrediente = IngredientesRecetas.objects.create(
                        receta=receta,
                        insumo_id=ingrediente_id,
                        cantidad=cantidad
                    )
                    #print(f"Creado: {nuevo_ingrediente.insumo.nombre}, Cantidad: {nuevo_ingrediente.cantidad}")

        return super().form_valid(form)


    
class EditarReceta_(LoginRequiredMixin, UpdateView):
    """Vista para editar una receta existente."""
    model = Receta
    form_class = FormRecetaEditar
    template_name = 'recetas/receta_form.html'
    success_url = reverse_lazy('lista_recetas')

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        # Obtener la receta actual
        receta = self.get_object()
        # Obtener los ingredientes relacionados filtrados por la receta y añadirlos al context
        ingredientes_relacionados = IngredientesRecetas.objects.filter(receta=receta)
        #print("Ingredientes relacionados:", ingredientes_relacionados)
        context['ingredientes_relacionados'] = ingredientes_relacionados
        context['ingredientes_disponibles'] = TipoInsumo.objects.all()
        return context

    def form_valid(self, form):
        #print("Datos enviados (POST):", self.request.POST)
        receta = form.save(commit=False)
        receta.save()

        # Procesar eliminaciones eliminar_
        ingredientes_ids = self.request.POST.getlist('eliminar_ingredientes[]') 
        eliminar_ingredientes_ids = [int(id) for id in eliminar_ingredientes_ids if id.isdigit()] 
        if eliminar_ingredientes_ids: 
            IngredientesRecetas.objects.filter(id__in=eliminar_ingredientes_ids).delete() 
            #print(f"Insumos eliminados: {eliminar_ingredientes_ids}")

        # Obtener las listas de datos enviados
        ingredientes_ids = self.request.POST.getlist('ingredientes[]')
        cantidades = self.request.POST.getlist('cantidad[]')

        # Validar los datos enviados y asegurarse de que sean consistentes
        valid_pairs = [
            (ingrediente_id, float(cantidad))
            for ingrediente_id, cantidad in zip(ingredientes_ids, cantidades)
            if ingrediente_id and cantidad
        ]

        # Crear un diccionario con las nuevas cantidades por insumo
        nuevas_cantidades = defaultdict(float)
        for ingrediente_id, cantidad in valid_pairs:
            nuevas_cantidades[ingrediente_id] += cantidad

        # Obtener los ingredientes existentes
        ingredientes_existentes = IngredientesRecetas.objects.filter(receta=receta)
        ingredientes_existentes_ids = {str(ing.insumo.id) for ing in ingredientes_existentes}

        # Actualizar o eliminar relaciones existentes
        with transaction.atomic():
            for ingrediente in ingredientes_existentes:
                if ingrediente.insumo.id in nuevas_cantidades:
                    # Actualizar cantidad
                    ingrediente.cantidad = nuevas_cantidades.pop(ingrediente.insumo.id)
                    ingrediente.save()
                elif ingrediente.id in eliminar_ingredientes_ids:
                    # Eliminar relaciones que están en la lista de eliminación 
                    ingrediente.delete() 
                    #print(f"Eliminado: {ingrediente.insumo.nombre}") 

        # Crear nuevas relaciones para los insumos restantes
            for ingrediente_id, cantidad in nuevas_cantidades.items():
                #print(f"Creando relación: Receta={receta}, Insumo ID={ingrediente_id}, Cantidad={cantidad}")
                IngredientesRecetas.objects.create(
                    receta=receta,
                    insumo_id=ingrediente_id,
                    cantidad=cantidad
                )   
        return super().form_valid(form)

class EliminarReceta(LoginRequiredMixin, DeleteView):
    """Vista para eliminar una receta."""
    model = Receta
    success_url = reverse_lazy('lista_recetas')

    def delete(self, request, *args, **kwargs):
        # Obtener la receta a eliminar
        receta = self.get_object()

        # Eliminar manualmente las relaciones en IngredientesRecetas
        receta.ingredientesrecetas_set.all().delete()

        # Llamar al método delete de la clase base para eliminar la receta
        return super().delete(request, *args, **kwargs)

def buscar_receta(request):
    """Función para buscar recetas con filtros y paginación."""
    recetas = Receta.objects.all().order_by('nombre')
    if request.method == 'POST':
        form = FiltrosReceta(request.POST)
        nombre = request.POST.get('nombre', None)
        hora = request.POST.get('hora', None)
        minuto = request.POST.get('minuto', None)
        if nombre:
            recetas = recetas.filter(nombre__icontains=nombre)
        if hora:
            recetas = recetas.filter(hora=hora)
        if minuto:
            recetas = recetas.filter(minuto=minuto)
    else:
        form = FiltrosReceta()

    paginator = Paginator(recetas, 100)
    page_number = request.POST.get("page")
    page_obj = paginator.get_page(page_number)
    context = {
        'object_list': page_obj,
        'page_obj': page_obj,
        'form': form
    } 
    return render(request, 'recetas/receta_list.html', context)


def eliminar_todas(request):
    """Función para eliminar múltiples recetas seleccionadas."""
    id_list = request.POST.getlist('pk_list[]')
    if id_list:
        for pk in id_list:
            try:
                receta = Receta.objects.get(pk=pk)
                receta.delete()
            except Receta.DoesNotExist:
                pass
    return redirect('lista_recetas')


def VerMenuSemanal(request, menu_id):
    """Vista detallada para un menú semanal específico."""
    menu_semanal = MenuSemanal.objects.get(id=menu_id)
    recetas_semana = menu_semanal.receta.all()
    dias = [dia[0] for dia in Receta.DIAS_CHOICES]
    turnos = [turno[0] for turno in Receta.TURNOS_CHOICES]
    context = {
        'recetas_semana': recetas_semana,
        'dias': dias,
        'turnos': turnos,
    }
    return render(request, 'recetas/menu_semanal_detail.html', context)


def NuevoMenu(request):
    """Función para crear un nuevo menú semanal, manejando solicitudes AJAX."""
    form_receta = FormReceta()
    form = FormMenuSemanal()
    if request.method == 'POST':
        if request.headers.get('X-Requested-With') == 'XMLHttpRequest':
            form = FormMenuSemanal(request.POST)
            if form.is_valid():
                menu_semanal = form.save()
                return JsonResponse({'ok': 'Menú semanal creado con éxito', 'menu_id': menu_semanal.id})
            else:
                return JsonResponse({'error': form.errors.as_json()}, status=400)
        else:
            form = FormMenuSemanal(request.POST)
            if form.is_valid():
                form.save()
                return redirect('list_menus')

    context = {'form': form, 'form_receta': form_receta}
    return render(request, 'recetas/nuevo_menu.html', context)


def ListRecetasEnMenus(request):
    """Vista para mostrar recetas en los menús semanales."""
    form = FormMenuSemanal()
    context = {'menus': MenuSemanal.objects.all(), 'form': form}
    return render(request, 'recetas/menu_semanal.html', context)


def AsociarRecetaMenu(request, menu_id):
    """Función para asociar una receta a un menú, manejando solicitudes AJAX."""
    menu = MenuSemanal.objects.get(id=menu_id)
    if request.method == 'POST':
        if request.headers.get('X-Requested-With') == 'XMLHttpRequest':
            form = FormAsociarReceta(request.POST)
            if form.is_valid():
                receta = form.cleaned_data['receta']
                menu.receta.add(receta)
                return JsonResponse({'ok': 'Receta añadida al menú correctamente'})
            else:
                return JsonResponse({'error': form.errors.as_json()}, status=400)
        else:
            form = FormAsociarReceta(request.POST)
            if form.is_valid():
                receta = form.cleaned_data['receta']
                menu.receta.add(receta)
                return redirect('list_menus')
    else:
        form = FormAsociarReceta()

    return render(request, 'recetas/asociar_receta_menu.html', {'menu': menu, 'form': form})


def EliminarRecetaMenu(request, menu_id, receta_id):
    """Función para eliminar una receta de un menú semanal."""
    menu = MenuSemanal.objects.get(id=menu_id)
    receta = menu.receta.get(id=receta_id)
    menu.receta.remove(receta)
    return redirect('list_menus')

def EliminarMenuSemanal(request, menu_id ):
    """
    Función para eliminar un menú semanal
    """
    # Obtener el menú semanal
    menu = MenuSemanal.objects.get(id = menu_id)
    # Desasociar todos las recetas relacionadas
    menu.receta.clear()
    # Eliminar el menu
    menu.delete()
    # Mensaje de éxito
    #messages.success(request, "El menú semanal fue eliminado exitosamente, junto con sus asociaciones.")
    return redirect('list_menus')


def ListMenusEnCatalogos(request):
    """Vista para mostrar menús en los catálogos."""
    form = FormCatalogoMenu()
    context = {'catalogos': CatalogoMenu.objects.all(), 'form': form}
    return render(request, 'recetas/catalogo_menu.html', context)


def NuevoCatalogo(request):
    """Función para crear un nuevo catálogo, manejando solicitudes AJAX."""
    form = FormCatalogoMenu(request.POST or None)
    if request.method == 'POST':
        if request.headers.get('X-Requested-With') == 'XMLHttpRequest':
            if form.is_valid():
                catalogo = form.save()
                return JsonResponse({'ok': 'Catálogo creado con éxito', 'catalogo_id': catalogo.id})
            else:
                return JsonResponse({'error': form.errors.as_json()}, status=400)
        else:
            if form.is_valid():
                form.save()
                return redirect('lista_recetas')

    context = {'form': form, 'form_receta': FormMenuSemanal()}
    return render(request, 'recetas/nuevo_catalogo.html', context)


def AsociarMenuCatalogo(request, catalogo_id):
    """Función para asociar un menú a un catálogo, manejando solicitudes AJAX."""
    catalogo = CatalogoMenu.objects.get(id=catalogo_id)
    if request.method == 'POST':
        if request.headers.get('X-Requested-With') == 'XMLHttpRequest':
            form = FormAsociarMenu(request.POST)
            if form.is_valid():
                menu = form.cleaned_data['menu']
                catalogo.menuSemanal.add(menu)
                return JsonResponse({'ok': 'Menú añadido al catálogo correctamente'})
            else:
                return JsonResponse({'error': form.errors.as_json()}, status=400)
        else:
            form = FormAsociarMenu(request.POST)
            if form.is_valid():
                menu = form.cleaned_data['menu']
                catalogo.menuSemanal.add(menu)
                return redirect('list_catalogos')
    else:
        form = FormAsociarMenu()

    return render(request, 'recetas/asociar_menu_catalogo.html', {'catalogo': catalogo, 'form': form})


def EliminarMenuCatalogo(request, catalogo_id, menu_id):
    """Función para eliminar un menú de un catálogo."""
    catalogo = CatalogoMenu.objects.get(id=catalogo_id)
    menu = catalogo.menuSemanal.get(id=menu_id)
    catalogo.menuSemanal.remove(menu)
    return redirect('list_catalogos')

def EliminarCatalogoMenu(request, catalogo_id):
    """
    Función para eliminar un catálogo de menú
    """
    # Obtener el catálogo de menú
    catalogo = CatalogoMenu.objects.get(id=catalogo_id)
    # Desasociar todos los menús semanales relacionados
    catalogo.menuSemanal.clear()
    # Eliminar el catálogo
    catalogo.delete()
    # Mensaje de éxito
    #messages.success(request, "El catálogo de menú fue eliminado exitosamente, junto con sus asociaciones.")
    return redirect('list_catalogos')