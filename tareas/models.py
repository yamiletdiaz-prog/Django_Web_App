"""
Modelos de la aplicación 'tareas'.
Define las tablas de la base de datos para Proyectos y Tareas.
"""
from django.db import models
from django.contrib.auth.models import User


class Proyecto(models.Model):
    """Modelo que representa un proyecto. Cada proyecto pertenece a un usuario."""
    nombre = models.CharField(max_length=200)       # Nombre del proyecto
    descripcion = models.TextField()                 # Descripción detallada del proyecto
    usuario = models.ForeignKey(User, on_delete=models.CASCADE)  # Dueño del proyecto (se elimina en cascada)

    def __str__(self):
        return self.nombre


class Tarea(models.Model):
    """Modelo que representa una tarea dentro de un proyecto."""
    titulo = models.CharField(max_length=200)        # Título de la tarea
    descripcion = models.TextField()                  # Descripción de la tarea
    completada = models.BooleanField(default=False)   # Estado: completada o pendiente
    proyecto = models.ForeignKey(Proyecto, on_delete=models.CASCADE)  # Proyecto al que pertenece

    def __str__(self):
        return self.titulo