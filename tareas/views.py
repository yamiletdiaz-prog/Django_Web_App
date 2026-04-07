"""
Vistas de la aplicación 'tareas'.
Contiene vistas basadas en clases (CBV) que manejan las solicitudes HTTP.
Usa LoginRequiredMixin para restringir el acceso a usuarios autenticados.
"""
from django.shortcuts import get_object_or_404, render, redirect
from django.views import View
from django.views.generic import ListView, CreateView, UpdateView, DeleteView, DetailView
from django.contrib.auth.mixins import LoginRequiredMixin
from django.contrib.auth import login
from django.urls import reverse_lazy, reverse
from .models import Proyecto, Tarea
from .forms import ProyectoForm, TareaForm, RegistroForm


# ===================== AUTENTICACIÓN =====================

def registro(request):
    """Vista para registrar un nuevo usuario. Al registrarse, inicia sesión automáticamente."""
    if request.method == 'POST':
        form = RegistroForm(request.POST)
        if form.is_valid():
            user = form.save()
            login(request, user)
            return redirect('proyectos')
    else:
        form = RegistroForm()
    return render(request, 'registration/registro.html', {'form': form})


# ===================== PROYECTOS =====================

class ListaProyectosView(LoginRequiredMixin, ListView):
    """Muestra la lista de proyectos del usuario autenticado."""
    model = Proyecto
    template_name = 'proyectos.html'
    context_object_name = 'proyectos'

    def get_queryset(self):
        return Proyecto.objects.filter(usuario=self.request.user)


class CrearProyectoView(LoginRequiredMixin, CreateView):
    """Crea un nuevo proyecto asignándolo al usuario actual."""
    model = Proyecto
    form_class = ProyectoForm
    template_name = 'crear_proyecto.html'
    success_url = reverse_lazy('proyectos')

    def form_valid(self, form):
        form.instance.usuario = self.request.user
        return super().form_valid(form)


class EditarProyectoView(LoginRequiredMixin, UpdateView):
    """Edita un proyecto existente. Solo el dueño puede editarlo."""
    model = Proyecto
    form_class = ProyectoForm
    template_name = 'editar_proyecto.html'
    pk_url_kwarg = 'proyecto_id'
    context_object_name = 'proyecto'

    def get_queryset(self):
        return Proyecto.objects.filter(usuario=self.request.user)

    def get_success_url(self):
        return reverse('detalle_proyecto', kwargs={'proyecto_id': self.object.id})


class EliminarProyectoView(LoginRequiredMixin, DeleteView):
    """Elimina un proyecto. Requiere confirmación por POST. Solo el dueño puede eliminarlo."""
    model = Proyecto
    template_name = 'eliminar_proyecto.html'
    pk_url_kwarg = 'proyecto_id'
    context_object_name = 'proyecto'
    success_url = reverse_lazy('proyectos')

    def get_queryset(self):
        return Proyecto.objects.filter(usuario=self.request.user)


class DetalleProyectoView(LoginRequiredMixin, DetailView):
    """Muestra el detalle de un proyecto con sus tareas. Permite agregar tareas desde aquí."""
    model = Proyecto
    template_name = 'detalle_proyecto.html'
    pk_url_kwarg = 'proyecto_id'
    context_object_name = 'proyecto'

    def get_queryset(self):
        return Proyecto.objects.filter(usuario=self.request.user)

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        context['tareas'] = self.object.tarea_set.all()
        context['form'] = TareaForm()
        return context

    def post(self, request, *args, **kwargs):
        self.object = self.get_object()
        form = TareaForm(request.POST)
        if form.is_valid():
            tarea = form.save(commit=False)
            tarea.proyecto = self.object
            tarea.save()
            return redirect('detalle_proyecto', proyecto_id=self.object.id)
        context = self.get_context_data()
        context['form'] = form
        return self.render_to_response(context)


# ===================== TAREAS =====================

class CrearTareaView(LoginRequiredMixin, CreateView):
    """Crea una nueva tarea dentro de un proyecto específico."""
    model = Tarea
    form_class = TareaForm
    template_name = 'crear_tarea.html'

    def dispatch(self, request, *args, **kwargs):
        self.proyecto = get_object_or_404(Proyecto, id=kwargs['proyecto_id'], usuario=request.user)
        return super().dispatch(request, *args, **kwargs)

    def form_valid(self, form):
        form.instance.proyecto = self.proyecto
        return super().form_valid(form)

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        context['proyecto'] = self.proyecto
        return context

    def get_success_url(self):
        return reverse('detalle_proyecto', kwargs={'proyecto_id': self.proyecto.id})


class EditarTareaView(LoginRequiredMixin, UpdateView):
    """Edita una tarea existente. Solo el dueño del proyecto puede editarla."""
    model = Tarea
    form_class = TareaForm
    template_name = 'editar_tarea.html'
    pk_url_kwarg = 'tarea_id'
    context_object_name = 'tarea'

    def get_queryset(self):
        return Tarea.objects.filter(proyecto__usuario=self.request.user)

    def get_success_url(self):
        return reverse('detalle_proyecto', kwargs={'proyecto_id': self.object.proyecto.id})


class EliminarTareaView(LoginRequiredMixin, DeleteView):
    """Elimina una tarea. Requiere confirmación por POST. Solo el dueño del proyecto puede eliminarla."""
    model = Tarea
    template_name = 'eliminar_tarea.html'
    pk_url_kwarg = 'tarea_id'
    context_object_name = 'tarea'

    def get_queryset(self):
        return Tarea.objects.filter(proyecto__usuario=self.request.user)

    def get_success_url(self):
        return reverse('detalle_proyecto', kwargs={'proyecto_id': self.object.proyecto.id})


class ToggleTareaView(LoginRequiredMixin, View):
    """Cambia el estado completada/pendiente de una tarea."""
    def post(self, request, tarea_id):
        tarea = get_object_or_404(Tarea, id=tarea_id, proyecto__usuario=request.user)
        tarea.completada = not tarea.completada
        tarea.save()
        return redirect('detalle_proyecto', proyecto_id=tarea.proyecto.id)