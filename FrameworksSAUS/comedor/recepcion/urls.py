from django.urls import path
from recepcion import views


urlpatterns = [
    path('', views.ListRecepciones.as_view(), name='lista_recepciones'),
    path('recepcion/<int:pk>/', views.RecepcionDetailView.as_view(), name='recepcion_detail'),
    path('nueva', views.NuevaRecepcion.as_view(), name='nueva_recepcion'),
    #path('nuevo_producto', views.NuevoProducto.as_view(), name='nuevo_producto'),
    path('editar/<int:pk>', views.EditarRecepcion.as_view(), name='editar_recepcion'),
    path('eliminar/<int:pk>', views.EliminarRecepcion.as_view(), name='eliminar_recepcion'),
    path('buscar-recepcion', views.buscar_recepcion, name='buscar_recepcion'),
    path('eliminar-recepciones/', views.eliminar_todas, name='eliminar_todas'),
    path('recepciones/',views.recepciones, name='recepciones'),

    path('lista/', views.lista_unidades_academicas, name='lista_unidades'),
    
]
