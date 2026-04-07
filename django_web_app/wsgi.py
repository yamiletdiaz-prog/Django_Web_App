"""
Configuración WSGI para el proyecto django_web_app.

Expone la aplicación WSGI como una variable a nivel de módulo llamada ``application``.
WSGI es el estándar para servir aplicaciones web Python en producción.

Más información: https://docs.djangoproject.com/en/6.0/howto/deployment/wsgi/
"""

import os

from django.core.wsgi import get_wsgi_application

# Establece el módulo de configuración por defecto de Django
os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'django_web_app.settings')

# Crea la aplicación WSGI
application = get_wsgi_application()
