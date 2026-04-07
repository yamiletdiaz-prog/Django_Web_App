from django.test import TestCase, Client
from django.contrib.auth.models import User
from django.urls import reverse
from .models import Proyecto, Tarea


# ──────────────────────────────────────────────
# Tests de Modelos
# ──────────────────────────────────────────────

class ProyectoModelTest(TestCase):
    def setUp(self):
        self.user = User.objects.create_user(username='testuser', password='testpass123')
        self.proyecto = Proyecto.objects.create(
            nombre='Proyecto Test',
            descripcion='Descripción de prueba',
            usuario=self.user
        )

    def test_crear_proyecto(self):
        self.assertEqual(self.proyecto.nombre, 'Proyecto Test')
        self.assertEqual(self.proyecto.usuario, self.user)

    def test_str_proyecto(self):
        self.assertEqual(str(self.proyecto), 'Proyecto Test')

    def test_proyecto_pertenece_a_usuario(self):
        self.assertEqual(self.proyecto.usuario.username, 'testuser')


class TareaModelTest(TestCase):
    def setUp(self):
        self.user = User.objects.create_user(username='testuser', password='testpass123')
        self.proyecto = Proyecto.objects.create(
            nombre='Proyecto Test',
            descripcion='Descripción de prueba',
            usuario=self.user
        )
        self.tarea = Tarea.objects.create(
            titulo='Tarea Test',
            descripcion='Descripción tarea',
            proyecto=self.proyecto
        )

    def test_crear_tarea(self):
        self.assertEqual(self.tarea.titulo, 'Tarea Test')
        self.assertFalse(self.tarea.completada)

    def test_str_tarea(self):
        self.assertEqual(str(self.tarea), 'Tarea Test')

    def test_tarea_pertenece_a_proyecto(self):
        self.assertEqual(self.tarea.proyecto, self.proyecto)

    def test_tarea_completada_default_false(self):
        self.assertFalse(self.tarea.completada)


# ──────────────────────────────────────────────
# Tests de Vistas
# ──────────────────────────────────────────────

class VistasSinAutenticacionTest(TestCase):
    """Verifica que las vistas protegidas redirigen al login."""

    def test_proyectos_requiere_login(self):
        response = self.client.get(reverse('proyectos'))
        self.assertEqual(response.status_code, 302)
        self.assertIn('/accounts/login/', response.url)

    def test_crear_proyecto_requiere_login(self):
        response = self.client.get(reverse('crear_proyecto'))
        self.assertEqual(response.status_code, 302)

    def test_registro_accesible_sin_login(self):
        response = self.client.get(reverse('registro'))
        self.assertEqual(response.status_code, 200)

    def test_login_accesible(self):
        response = self.client.get(reverse('login'))
        self.assertEqual(response.status_code, 200)


class RegistroViewTest(TestCase):
    def test_registro_exitoso(self):
        response = self.client.post(reverse('registro'), {
            'username': 'nuevo_usuario',
            'email': 'nuevo@test.com',
            'password1': 'contraseña_segura_123!',
            'password2': 'contraseña_segura_123!',
        })
        self.assertEqual(response.status_code, 302)
        self.assertTrue(User.objects.filter(username='nuevo_usuario').exists())

    def test_registro_passwords_no_coinciden(self):
        response = self.client.post(reverse('registro'), {
            'username': 'nuevo_usuario',
            'email': 'nuevo@test.com',
            'password1': 'contraseña_segura_123!',
            'password2': 'otra_contraseña_456!',
        })
        self.assertEqual(response.status_code, 200)
        self.assertFalse(User.objects.filter(username='nuevo_usuario').exists())


class ProyectoViewsTest(TestCase):
    def setUp(self):
        self.client = Client()
        self.user = User.objects.create_user(username='testuser', password='testpass123')
        self.other_user = User.objects.create_user(username='otheruser', password='testpass123')
        self.client.login(username='testuser', password='testpass123')
        self.proyecto = Proyecto.objects.create(
            nombre='Mi Proyecto',
            descripcion='Descripción',
            usuario=self.user
        )

    def test_lista_proyectos(self):
        response = self.client.get(reverse('proyectos'))
        self.assertEqual(response.status_code, 200)
        self.assertContains(response, 'Mi Proyecto')

    def test_no_ve_proyectos_de_otro_usuario(self):
        Proyecto.objects.create(nombre='Otro Proyecto', descripcion='Otro', usuario=self.other_user)
        response = self.client.get(reverse('proyectos'))
        self.assertNotContains(response, 'Otro Proyecto')

    def test_crear_proyecto(self):
        response = self.client.post(reverse('crear_proyecto'), {
            'nombre': 'Nuevo Proyecto',
            'descripcion': 'Nueva descripción',
        })
        self.assertEqual(response.status_code, 302)
        self.assertTrue(Proyecto.objects.filter(nombre='Nuevo Proyecto').exists())

    def test_detalle_proyecto(self):
        response = self.client.get(reverse('detalle_proyecto', args=[self.proyecto.id]))
        self.assertEqual(response.status_code, 200)
        self.assertContains(response, 'Mi Proyecto')

    def test_editar_proyecto(self):
        response = self.client.post(
            reverse('editar_proyecto', args=[self.proyecto.id]),
            {'nombre': 'Proyecto Editado', 'descripcion': 'Editado'}
        )
        self.assertEqual(response.status_code, 302)
        self.proyecto.refresh_from_db()
        self.assertEqual(self.proyecto.nombre, 'Proyecto Editado')

    def test_eliminar_proyecto(self):
        response = self.client.post(reverse('eliminar_proyecto', args=[self.proyecto.id]))
        self.assertEqual(response.status_code, 302)
        self.assertFalse(Proyecto.objects.filter(id=self.proyecto.id).exists())

    def test_no_puede_ver_proyecto_ajeno(self):
        proyecto_ajeno = Proyecto.objects.create(
            nombre='Ajeno', descripcion='Ajeno', usuario=self.other_user
        )
        response = self.client.get(reverse('detalle_proyecto', args=[proyecto_ajeno.id]))
        self.assertEqual(response.status_code, 404)


class TareaViewsTest(TestCase):
    def setUp(self):
        self.client = Client()
        self.user = User.objects.create_user(username='testuser', password='testpass123')
        self.client.login(username='testuser', password='testpass123')
        self.proyecto = Proyecto.objects.create(
            nombre='Proyecto', descripcion='Desc', usuario=self.user
        )
        self.tarea = Tarea.objects.create(
            titulo='Tarea 1', descripcion='Desc tarea', proyecto=self.proyecto
        )

    def test_crear_tarea_en_detalle(self):
        response = self.client.post(
            reverse('detalle_proyecto', args=[self.proyecto.id]),
            {'titulo': 'Nueva Tarea', 'descripcion': 'Desc'}
        )
        self.assertEqual(response.status_code, 302)
        self.assertTrue(Tarea.objects.filter(titulo='Nueva Tarea').exists())

    def test_toggle_tarea(self):
        self.assertFalse(self.tarea.completada)
        response = self.client.post(reverse('toggle_tarea', args=[self.tarea.id]))
        self.assertEqual(response.status_code, 302)
        self.tarea.refresh_from_db()
        self.assertTrue(self.tarea.completada)

    def test_editar_tarea(self):
        response = self.client.post(
            reverse('editar_tarea', args=[self.tarea.id]),
            {'titulo': 'Tarea Editada', 'descripcion': 'Editada', 'completada': False}
        )
        self.assertEqual(response.status_code, 302)
        self.tarea.refresh_from_db()
        self.assertEqual(self.tarea.titulo, 'Tarea Editada')

    def test_eliminar_tarea(self):
        response = self.client.post(reverse('eliminar_tarea', args=[self.tarea.id]))
        self.assertEqual(response.status_code, 302)
        self.assertFalse(Tarea.objects.filter(id=self.tarea.id).exists())
