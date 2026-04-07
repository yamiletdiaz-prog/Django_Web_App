"""
Configuración del panel de administración de Django para la app 'tareas'.
Permite gestionar Proyectos y Tareas desde /admin/.
"""
from django.contrib import admin
from .models import Proyecto, Tarea


class TareaInline(admin.TabularInline):
    """Permite ver y editar tareas directamente dentro del formulario de un proyecto."""
    model = Tarea
    extra = 1  # Muestra 1 formulario vacío extra para agregar tareas


@admin.register(Proyecto)
class ProyectoAdmin(admin.ModelAdmin):
    """Configuración de la vista de Proyectos en el admin."""
    list_display = ('nombre', 'usuario', 'descripcion_corta')  # Columnas visibles en la lista
    list_filter = ('usuario',)                                  # Filtro lateral por usuario
    search_fields = ('nombre', 'descripcion')                   # Campos para búsqueda
    inlines = [TareaInline]                                     # Tareas inline dentro del proyecto

    def descripcion_corta(self, obj):
        """Muestra una versión recortada de la descripción (máx. 50 caracteres)."""
        return obj.descripcion[:50] + '...' if len(obj.descripcion) > 50 else obj.descripcion
    descripcion_corta.short_description = 'Descripción'


@admin.register(Tarea)
class TareaAdmin(admin.ModelAdmin):
    list_display = ('titulo', 'proyecto', 'completada')
    list_filter = ('completada', 'proyecto')
    search_fields = ('titulo', 'descripcion')
    list_editable = ('completada',)