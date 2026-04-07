"""
Configuración ASGI para el proyecto django_web_app.

Expone la aplicación ASGI como una variable a nivel de módulo llamada ``application``.
ASGI es el estándar para aplicaciones asíncronas en Django.

Más información: https://docs.djangoproject.com/en/6.0/howto/deployment/asgi/
"""

import os

from django.core.asgi import get_asgi_application

# Establece el módulo de configuración por defecto de Django
os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'django_web_app.settings')

# Crea la aplicación ASGI
application = get_asgi_application()
