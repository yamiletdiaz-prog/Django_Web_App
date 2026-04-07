"""
Configuración de Django para el proyecto django_web_app.

Generado con 'django-admin startproject' usando Django 6.0.3.

Más información: https://docs.djangoproject.com/en/6.0/topics/settings/
Lista completa de configuraciones: https://docs.djangoproject.com/en/6.0/ref/settings/
"""

from pathlib import Path

# Ruta base del proyecto. Se construyen rutas internas así: BASE_DIR / 'subcarpeta'.
BASE_DIR = Path(__file__).resolve().parent.parent


# Configuración rápida de desarrollo - NO usar en producción
# Ver: https://docs.djangoproject.com/en/6.0/howto/deployment/checklist/

# ADVERTENCIA DE SEGURIDAD: mantener la clave secreta oculta en producción
SECRET_KEY = 'django-insecure-@c3wlukavcu^mvam5@m$(!07-9nud#ts#vx3h4du@5ym!z5xal'

# ADVERTENCIA DE SEGURIDAD: no activar debug en producción
DEBUG = True

# Hosts permitidos para servir la aplicación (vacío = solo localhost en desarrollo)
ALLOWED_HOSTS = []


# Definición de aplicaciones instaladas

INSTALLED_APPS = [
    'django.contrib.admin',        # Panel de administración
    'django.contrib.auth',         # Sistema de autenticación
    'django.contrib.contenttypes', # Marco de tipos de contenido
    'django.contrib.sessions',     # Manejo de sesiones
    'django.contrib.messages',     # Sistema de mensajes
    'django.contrib.staticfiles',  # Archivos estáticos
    'tareas',                      # Aplicación principal de tareas y proyectos
]

# Middleware: capas de procesamiento de solicitudes/respuestas
MIDDLEWARE = [
    'django.middleware.security.SecurityMiddleware',             # Seguridad HTTP
    'django.contrib.sessions.middleware.SessionMiddleware',      # Sesiones
    'django.middleware.common.CommonMiddleware',                 # Operaciones comunes
    'django.middleware.csrf.CsrfViewMiddleware',                # Protección CSRF
    'django.contrib.auth.middleware.AuthenticationMiddleware',   # Autenticación
    'django.contrib.messages.middleware.MessageMiddleware',      # Mensajes
    'django.middleware.clickjacking.XFrameOptionsMiddleware',   # Protección clickjacking
]

# Módulo raíz de configuración de URLs
ROOT_URLCONF = 'django_web_app.urls'

# Configuración de plantillas HTML
TEMPLATES = [
    {
        'BACKEND': 'django.template.backends.django.DjangoTemplates',
        'DIRS': [BASE_DIR / "templates"],  # Directorio global de plantillas
        'APP_DIRS': True,                  # Buscar plantillas dentro de cada app
        'OPTIONS': {
            'context_processors': [
                'django.template.context_processors.request',   # Acceso a request en plantillas
                'django.contrib.auth.context_processors.auth',  # Acceso a usuario autenticado
                'django.contrib.messages.context_processors.messages',  # Mensajes en plantillas
            ],
        },
    },
]

# Punto de entrada de la aplicación WSGI
WSGI_APPLICATION = 'django_web_app.wsgi.application'


# Base de datos
# https://docs.djangoproject.com/en/6.0/ref/settings/#databases

DATABASES = {
    'default': {
        'ENGINE': 'django.db.backends.sqlite3',  # Motor SQLite (ligero, ideal para desarrollo)
        'NAME': BASE_DIR / 'db.sqlite3',          # Ruta al archivo de la base de datos
    }
}


# Validadores de contraseñas
# https://docs.djangoproject.com/en/6.0/ref/settings/#auth-password-validators

AUTH_PASSWORD_VALIDATORS = [
    {
        'NAME': 'django.contrib.auth.password_validation.UserAttributeSimilarityValidator',
        # Evita contraseñas similares a datos del usuario
    },
    {
        'NAME': 'django.contrib.auth.password_validation.MinimumLengthValidator',
        # Requiere longitud mínima de contraseña
    },
    {
        'NAME': 'django.contrib.auth.password_validation.CommonPasswordValidator',
        # Rechaza contraseñas comunes
    },
    {
        'NAME': 'django.contrib.auth.password_validation.NumericPasswordValidator',
        # Rechaza contraseñas solo numéricas
    },
]


# Internacionalización
# https://docs.djangoproject.com/en/6.0/topics/i18n/

LANGUAGE_CODE = 'es'  # Idioma por defecto (español)

TIME_ZONE = 'UTC'  # Zona horaria

USE_I18N = True  # Activar traducciones

USE_TZ = True  # Usar zonas horarias conscientes


# Archivos estáticos (CSS, JavaScript, imágenes)
# https://docs.djangoproject.com/en/6.0/howto/static-files/

# Tipo de campo auto-incremental por defecto para claves primarias
DEFAULT_AUTO_FIELD = 'django.db.models.BigAutoField'

STATIC_URL = 'static/'  # URL base para archivos estáticos

STATICFILES_DIRS = [
    BASE_DIR / "static",  # Carpeta global de archivos estáticos
]

STATIC_ROOT = BASE_DIR / "staticfiles"  # Destino para collectstatic en producción

# Configuración de inicio de sesión (Login)

LOGIN_URL = '/accounts/login/'          # URL de la página de login
LOGIN_REDIRECT_URL = '/proyectos/'      # Redirección después de iniciar sesión
LOGOUT_REDIRECT_URL = '/accounts/login/'  # Redirección después de cerrar sesión