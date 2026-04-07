# Django Web App - Gestor de Proyectos y Tareas

Aplicación web desarrollada con **Django 6.0** que permite a los usuarios gestionar proyectos y tareas de forma organizada. Cada usuario puede crear, editar y eliminar sus propios proyectos, y dentro de cada proyecto administrar tareas con estado de completado.

## Características

- **Autenticación de usuarios**: registro, inicio de sesión y cierre de sesión.
- **CRUD de Proyectos**: crear, ver, editar y eliminar proyectos.
- **CRUD de Tareas**: crear, editar, eliminar y marcar tareas como completadas.
- **Acceso restringido**: cada usuario solo ve y gestiona sus propios proyectos.
- **Interfaz con Bootstrap 5**: diseño responsivo y limpio.
- **Panel de administración**: acceso al admin de Django.

## Tecnologías

- Python 3
- Django 6.0.3
- SQLite (base de datos por defecto)
- Bootstrap 5.3
- HTML/CSS

## Estructura del Proyecto

```
django_web_app/       # Configuración principal de Django (settings, urls, wsgi)
tareas/               # Aplicación principal
├── models.py         # Modelos: Proyecto y Tarea
├── views.py          # Vistas basadas en clases (CBV)
├── forms.py          # Formularios (registro, proyecto, tarea)
├── urls.py           # Rutas de la aplicación
├── templates/        # Plantillas HTML
│   ├── base.html
│   ├── proyectos.html
│   ├── crear_proyecto.html
│   ├── editar_proyecto.html
│   ├── eliminar_proyecto.html
│   ├── detalle_proyecto.html
│   ├── crear_tarea.html
│   ├── editar_tarea.html
│   ├── eliminar_tarea.html
│   └── registration/
│       ├── login.html
│       └── registro.html
└── migrations/       # Migraciones de la base de datos
static/css/           # Archivos CSS personalizados
```

## Instalación

1. **Clonar el repositorio:**
   ```bash
   git clone https://github.com/tu-usuario/tu-repositorio.git
   cd tu-repositorio
   ```

2. **Crear y activar un entorno virtual:**
   ```bash
   python -m venv mi_env
   # Windows
   mi_env\Scripts\activate
   # Linux/Mac
   source mi_env/bin/activate
   ```

3. **Instalar dependencias:**
   ```bash
   pip install django
   ```

4. **Aplicar migraciones:**
   ```bash
   python manage.py migrate
   ```

5. **Crear un superusuario (opcional, para acceder al admin):**
   ```bash
   python manage.py createsuperuser
   ```

6. **Ejecutar el servidor de desarrollo:**
   ```bash
   python manage.py runserver
   ```

7. **Abrir en el navegador:**
   ```
   http://127.0.0.1:8000/
   ```

## Uso

1. Regístrate con un nuevo usuario o inicia sesión.
2. Crea un proyecto desde el botón "Crear proyecto".
3. Dentro de cada proyecto, agrega tareas y márcalas como completadas.
4. Edita o elimina proyectos y tareas según lo necesites.
