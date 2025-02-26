from django.urls import path
from recetas import views

urlpatterns = [
    path('', views.ListRecetas.as_view(), name='lista_recetas'),
    path('receta/<int:pk>/', views.RecetaDetailView.as_view(), name='receta_detail'),
    path('nueva', views.NuevaReceta.as_view(), name='nueva_receta'),
    path('editar/<int:pk>', views.EditarReceta.as_view(), name='editar_receta'),
    path('eliminar/<int:pk>', views.EliminarReceta.as_view(), name='eliminar_receta'),
    path('buscar-receta', views.buscar_receta, name='buscar_receta'),
    path('eliminar-recetas/', views.eliminar_todas, name='eliminar_todas'),
    ##                          MenuSemanal
    path('nuevo-menu', views.NuevoMenu, name='nuevo_menu'),
    path('lista-menu/', views.ListRecetasEnMenus, name='list_menus' ),
    path('asociar-receta_a_menu/<int:menu_id>', views.AsociarRecetaMenu, name='asociar_receta_menu'),
    path('ver-menu/<int:menu_id>',views.VerMenuSemanal, name='ver_menu_semanal'),
    path('eliminar-receta_menu/<int:menu_id>/<int:receta_id>/',views.EliminarRecetaMenu, name ='eliminar_receta_menu'),
    path('menu_semanal/<int:menu_id>/eliminar/', views.EliminarMenuSemanal, name='eliminar_menu'),
    ##                          CatalogoMenu
    path('nuevo-catalogo', views.NuevoCatalogo, name='nuevo_catalogo'),
    path('catalogos-de-menus/', views.ListMenusEnCatalogos, name='list_catalogos'),
    path('asociar-menu-a-catalogo/<int:catalogo_id>', views.AsociarMenuCatalogo, name='asociar_menu_catalogo'),
    path('eliminar-menu-semanal/<int:catalogo_id>/<int:menu_id>/', views.EliminarMenuCatalogo, name='eliminar_menu_catalogo'),
     path('catalogo_menu/<int:catalogo_id>/eliminar/', views.EliminarCatalogoMenu, name='eliminar_catalogo'),
]