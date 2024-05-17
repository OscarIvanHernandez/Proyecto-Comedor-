from django.urls import path
from almacen import views

urlpatterns = [
    # TIPO INSUMO
    path('tipo/', views.ListTipoInsumos.as_view(), name='lista_tipo_insumo'),
    path('buscar-tipo/', views.buscar_tipo, name='buscar_tipo'),
    path('nuevo-tipo/', views.NuevoTipoInsumo.as_view(), name='nuevo_tipo_insumo'),
    path('editar-tipo/<int:pk>/', views.EditarTipoInsumo.as_view(), name='editar_tipo_insumo'),
    path('eliminar-tipo/<int:pk>/', views.EliminarTipoInsumo.as_view(), name='eliminar_tipo_insumo'),
    path('eliminar-tipos/', views.eliminar_tipos, name='eliminar_tipos'),

    # INSUMO
    path('insumo/', views.ListInsumos.as_view(), name='lista_insumo'),
    path('buscar-insumo/', views.buscar_insumo, name='buscar_insumo'),
    path('nuevo-insumo/', views.NuevoInsumo.as_view(), name='nuevo_insumo'),
    path('editar-insumo/<int:pk>/', views.EditarInsumo.as_view(), name='editar_insumo'),
    path('eliminar-insumo/<int:pk>/', views.EliminarInsumo.as_view(), name='eliminar_insumo'),
    path('eliminar-insumos/', views.eliminar_tipos, name='eliminar_insumos'),
    path('buscar-insumo-por-tipo/<int:tipo_insumo_id>/', views.buscar_insumo_por_tipo, name='buscar_insumo_por_tipo'),
    #path('insumo-pdf/', views.ListInsumosPdf.as_view(), name='lista_insumo_pdf'),

    # TIPO INSUMO LIMPIEZA
    path('tipo-limpieza/', views.ListTipoInsumosLimpieza.as_view(), name='lista_tipo_insumo_limpieza'),
    path('buscar-tipo-limpieza/', views.buscar_tipo_limpieza, name='buscar_tipo_insumo_limpieza'),
    path('nuevo-tipo-limpieza/', views.NuevoTipoInsumoLimpieza.as_view(), name='nuevo_tipo_insumo_limpieza'),
    path('editar-tipo-limpieza/<int:pk>/', views.EditarTipoInsumoLimpieza.as_view(), name='editar_tipo_insumo_limpieza'),
    path('eliminar-tipo-limpieza/<int:pk>/', views.EliminarTipoInsumoLimpieza.as_view(), name='eliminar_tipo_insumo_limpieza'),
    path('buscar-insumo-limpieza-por-tipo/<int:tipo_insumo_id>/', views.buscar_insumo_limpieza_por_tipo, name='buscar_insumo_limpieza_por_tipo'),

    # INSUMO LIMPIEZA
    path('insumo-limpieza/', views.ListInsumosLimpieza.as_view(), name='lista_insumo_limpieza'),
    path('buscar-insumo-limpieza/', views.buscar_insumo_limpieza, name='buscar_insumo_limpieza'),
    path('nuevo-insumo-limpieza/', views.NuevoInsumoLimpieza.as_view(), name='nuevo_insumo_limpieza'),
    path('editar-insumo-limpieza/<int:pk>/', views.EditarInsumoLimpieza.as_view(), name='editar_insumo_limpieza'),
    path('eliminar-insumo-limpieza/<int:pk>/', views.EliminarInsumoLimpieza.as_view(), name='eliminar_insumo_limpieza'),

    # PDF INSUMOS
    path('seleccionar-insumos/', views.Seleccion_insumos.as_view(), name='seleccionar_insumos'),
    path('generar-reporte-pdf/', views.generar_reporte_pdf, name='generar_reporte_pdf'),

    # PDF INSUMOS LIMPIEZA
    path('seleccionar-insumos-limpieza/', views.SeleccionInsumosLimpieza.as_view(), name='seleccionar_insumos_limpieza'),
    path('generar-reporte-pdf-limpieza/', views.generar_reporte_pdf_limpieza, name='generar_reporte_pdf_limpieza'),
]
