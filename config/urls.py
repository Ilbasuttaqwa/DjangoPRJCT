"""Daftar URL tingkat proyek yang menghubungkan path dengan aplikasi Django."""
from django.contrib import admin
from django.urls import include, path

urlpatterns = [
    # Halaman administrasi bawaan Django.
    path('admin/', admin.site.urls),
    # URL halaman utama dan CRUD produk didefinisikan di aplikasi produk.
    path('', include('produk.urls')),
]
