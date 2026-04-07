"""
Configuración de URLs de la aplicación 'tareas'.
Define todas las rutas para autenticación, proyectos y tareas.
"""
from django.urls import path
from django.shortcuts import redirect
from . import views
from django.contrib.auth import views as auth_views
from .forms import LoginForm

urlpatterns = [
    # --- Página de inicio: redirige a la lista de proyectos ---
    path('', lambda request: redirect('proyectos'), name='inicio'),

    # --- Proyectos ---
    path('proyectos/', views.ListaProyectosView.as_view(), name='proyectos'),                                    # Lista de proyectos
    path('proyectos/nuevo/', views.CrearProyectoView.as_view(), name='crear_proyecto'),                           # Crear nuevo proyecto
    path('proyectos/<int:proyecto_id>/', views.DetalleProyectoView.as_view(), name='detalle_proyecto'),           # Detalle de un proyecto
    path('proyectos/<int:proyecto_id>/editar/', views.EditarProyectoView.as_view(), name='editar_proyecto'),      # Editar proyecto
    path('proyectos/<int:proyecto_id>/eliminar/', views.EliminarProyectoView.as_view(), name='eliminar_proyecto'),# Eliminar proyecto

    # --- Tareas ---
    path('proyectos/<int:proyecto_id>/tarea/nueva/', views.CrearTareaView.as_view(), name='crear_tarea'),         # Crear tarea en un proyecto
    path('tarea/<int:tarea_id>/toggle/', views.ToggleTareaView.as_view(), name='toggle_tarea'),                   # Cambiar estado de tarea
    path('tarea/<int:tarea_id>/editar/', views.EditarTareaView.as_view(), name='editar_tarea'),                   # Editar tarea
    path('tarea/<int:tarea_id>/eliminar/', views.EliminarTareaView.as_view(), name='eliminar_tarea'),             # Eliminar tarea

    # --- Autenticación ---
    path('accounts/login/', auth_views.LoginView.as_view(
        authentication_form=LoginForm
    ), name='login'),                                                                                # Inicio de sesión
    path('accounts/logout/', auth_views.LogoutView.as_view(), name='logout'),                        # Cierre de sesión
    path('accounts/registro/', views.registro, name='registro'),                                    # Registro de usuario
]

