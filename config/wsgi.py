"""Titik masuk WSGI untuk server aplikasi web Django."""

import os

from django.core.wsgi import get_wsgi_application

os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'config.settings')

# Server WSGI mencari objek bernama ``application`` untuk meneruskan request.
application = get_wsgi_application()
