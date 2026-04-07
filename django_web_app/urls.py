"""
Configuración de URLs principal del proyecto django_web_app.

La lista `urlpatterns` enruta las URLs a las vistas correspondientes.
Más información: https://docs.djangoproject.com/en/6.0/topics/http/urls/
"""
from django.contrib import admin
from django.urls import path, include

urlpatterns = [
    path('admin/', admin.site.urls),       # Panel de administración de Django
    path('', include('tareas.urls')),       # Incluye todas las URLs de la app 'tareas'
]