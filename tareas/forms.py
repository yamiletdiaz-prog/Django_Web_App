"""
Formularios de la aplicación 'tareas'.
Define los formularios para registro de usuarios, proyectos, tareas e inicio de sesión.
Todos usan clases CSS de Bootstrap ('form-control') para estilizar los campos.
"""
from django import forms
from .models import Proyecto, Tarea
from django.contrib.auth.forms import AuthenticationForm, UserCreationForm
from django.contrib.auth.models import User


class RegistroForm(UserCreationForm):
    """Formulario de registro de nuevos usuarios. Extiende UserCreationForm con campo de email."""
    email = forms.EmailField(required=True, widget=forms.EmailInput(attrs={'class': 'form-control'}))

    class Meta:
        model = User
        fields = ['username', 'email', 'password1', 'password2']  # Campos del formulario

    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        # Aplica estilo Bootstrap a cada campo
        self.fields['username'].widget.attrs.update({'class': 'form-control'})
        self.fields['password1'].widget.attrs.update({'class': 'form-control'})
        self.fields['password2'].widget.attrs.update({'class': 'form-control'})


class ProyectoForm(forms.ModelForm):
    """Formulario para crear y editar proyectos."""

    class Meta:
        model = Proyecto
        fields = ['nombre', 'descripcion']  # Solo nombre y descripción (usuario se asigna en la vista)
        widgets = {
            'nombre': forms.TextInput(attrs={'class': 'form-control'}),
            'descripcion': forms.Textarea(attrs={'class': 'form-control'}),
        }


class TareaForm(forms.ModelForm):
    """Formulario para crear y editar tareas."""

    class Meta:
        model = Tarea
        fields = ['titulo', 'descripcion', 'completada']  # Campos editables de la tarea
        widgets = {
            'titulo': forms.TextInput(attrs={'class': 'form-control'}),
            'descripcion': forms.Textarea(attrs={'class': 'form-control'}),
            'completada': forms.CheckboxInput(attrs={'class': 'form-check-input'}),
        }


class LoginForm(AuthenticationForm):
    """Formulario de inicio de sesión personalizado con estilos Bootstrap."""

    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        # Aplica estilo Bootstrap a los campos de usuario y contraseña
        self.fields['username'].widget.attrs.update({'class': 'form-control'})
        self.fields['password'].widget.attrs.update({'class': 'form-control'})