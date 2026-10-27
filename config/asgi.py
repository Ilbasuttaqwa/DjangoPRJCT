"""Titik masuk ASGI untuk server yang mendukung aplikasi asinkron."""

import os

from django.core.asgi import get_asgi_application

os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'config.settings')

# Server ASGI mencari objek bernama ``application`` untuk menjalankan Django.
application = get_asgi_application()
