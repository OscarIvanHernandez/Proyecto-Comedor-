from django.core.management.base import BaseCommand
from django.contrib.auth.models import Group, Permission
from django.contrib.contenttypes.models import ContentType
from almacen.models import Insumo, TipoInsumo
from recetas.models import Receta


class Command(BaseCommand):
    help = 'Carga grupos y permisos en la base de datos'

    def handle(self, *args, **options):
        # Crear los grupos
        admin_group, created = Group.objects.get_or_create(name='Administrador')
        if created:
            admin_group.save()

        admin_group, created = Group.objects.get_or_create(name='Nutriologo Almacenista')
        if created:
            admin_group.save()
        
        admin_group, created = Group.objects.get_or_create(name='Nutriologo de Distribuciòn')
        if created:
            admin_group.save()
            
        admin_group, created = Group.objects.get_or_create(name='Nutriologa Administrativa')
        if created:
            admin_group.save()
        
        admin_group, created = Group.objects.get_or_create(name='Chef ejecutivo')
        if created:
            admin_group.save()

        admin_group, created = Group.objects.get_or_create(name='Cocina caliente turno 1')
        if created:
            admin_group.save()
        
        admin_group, created = Group.objects.get_or_create(name='Cocina caliente turno vespertino')
        if created:
            admin_group.save()

        admin_group, created = Group.objects.get_or_create(name='Cocina frìa')
        if created:
            admin_group.save()
            
        admin_group, created = Group.objects.get_or_create(name='Chef almacenista')
        if created:
            admin_group.save()
            
        # Asignar permisos a los grupos
        # Administrador
        admin_group = Group.objects.get(name='Administrador')
        all_permissions = Permission.objects.all()
        admin_group.permissions.set(all_permissions)

        # Chef
        content_type_receta = ContentType.objects.get_for_model(Receta)
        content_type_insumo = ContentType.objects.get_for_model(Insumo)
        content_type_tipo_insumo = ContentType.objects.get_for_model(TipoInsumo)

        permisos_receta = Permission.objects.filter(content_type=content_type_receta)
        permisos_receta_add = Permission.objects.filter(content_type=content_type_receta, codename='add_receta')
        permisos_receta_change = Permission.objects.filter(content_type=content_type_receta, codename='change_receta')
        permisos_receta_delete = Permission.objects.filter(content_type=content_type_receta, codename='delete_receta')
        permisos_receta_view = Permission.objects.filter(content_type=content_type_receta, codename='view_receta')
                
        permiso_insumo = Permission.objects.get(content_type=content_type_insumo, codename='view_insumo')
        permiso_insumo_add = Permission.objects.get(content_type=content_type_insumo, codename='add_insumo')
        permiso_insumo_change = Permission.objects.get(content_type=content_type_insumo, codename='change_insumo')
        permiso_insumo_delete = Permission.objects.get(content_type=content_type_insumo, codename='delete_insumo')
        permiso_insumo_view = Permission.objects.get(content_type=content_type_insumo, codename='view_insumo')
        
        permisos_tipo_insumo = Permission.objects.filter(content_type=content_type_tipo_insumo)
        permisos_tipo_insumo_add = Permission.objects.filter(content_type=content_type_tipo_insumo, codename='add_tipo_insumo')
        permisos_tipo_insumo_change = Permission.objects.filter(content_type=content_type_tipo_insumo, codename='change_tipo_insumo')
        permisos_tipo_insumo_delete = Permission.objects.filter(content_type=content_type_tipo_insumo, codename='delete_tipo_insumo')
        permisos_tipo_insumo_view = Permission.objects.filter(content_type=content_type_tipo_insumo, codename='view_tipo_insumo')

        # Nutriologo almacenista
        nutr_alm_group, created = Group.objects.get_or_create(name='Nutriologa almacenista')
        nutr_alm_group.permissions.set([permiso_insumo.id, permiso_insumo_add.id, permiso_insumo_change.id, permiso_insumo_delete.id, permiso_insumo_view.id])
        nutr_alm_group.permissions.add(*permisos_tipo_insumo.values_list('id', flat=True), *permisos_receta.values_list('id', flat=True))
        
        # Nutriologo de distribuciòn
        nutr_distr_group, created = Group.objects.get_or_create(name='Nutriologo de Distribuciòn')
        nutr_distr_group.permissions.add(permiso_insumo.id, permiso_insumo_change.id, permiso_insumo_view.id)
        nutr_distr_group.permissions.add(*permisos_tipo_insumo.values_list('id', flat=True), *permisos_receta.values_list('id', flat=True))
        
        # Nutriologo administrativa
        nutr_admin_group, created = Group.objects.get_or_create(name='Nutriologa Administrativa')
        nutr_admin_group.permissions.add(permiso_insumo.id, permiso_insumo_change.id, permiso_insumo_view.id)
        nutr_admin_group.permissions.add(*permisos_receta.values_list('id', flat=True))
        
        # Chef ejecutivo
        chef_ejec_group, created = Group.objects.get_or_create(name='Chef ejecutivo')
        chef_ejec_group.permissions.add(*permisos_receta.values_list('id', flat=True))
        chef_ejec_group.permissions.add(permiso_insumo.id, permiso_insumo_view.id)
        chef_ejec_group.permissions.add(*permisos_tipo_insumo.values_list('id', flat=True))
        
        # Cocina caliente turno 1
        chef_t1_group, created = Group.objects.get_or_create(name='Cocina caliente turno 1')
        chef_t1_group.permissions.set(list(permisos_receta.values_list('id', flat=True)) + 
            list(permisos_receta_add.values_list('id', flat=True)) + 
            list(permisos_receta_change.values_list('id', flat=True)) + 
            list(permisos_receta_delete.values_list('id', flat=True)) + 
            list(permisos_receta_view.values_list('id', flat=True)))
        
        # Cocina caliente turno vespertino
        chef_tv_group, created = Group.objects.get_or_create(name='Cocina caliente turno vespertino')
        chef_tv_group.permissions.set(list(permisos_receta.values_list('id', flat=True)) + 
            list(permisos_receta_add.values_list('id', flat=True)) + 
            list(permisos_receta_change.values_list('id', flat=True)) + 
            list(permisos_receta_delete.values_list('id', flat=True)) + 
            list(permisos_receta_view.values_list('id', flat=True)))
        
        # Cocina fria
        chef_fria_group, created = Group.objects.get_or_create(name='Cocina frìa')
        chef_fria_group.permissions.set(list(permisos_receta.values_list('id', flat=True)) + 
            list(permisos_receta_add.values_list('id', flat=True)) + 
            list(permisos_receta_change.values_list('id', flat=True)) + 
            list(permisos_receta_delete.values_list('id', flat=True)) + 
            list(permisos_receta_view.values_list('id', flat=True)))
