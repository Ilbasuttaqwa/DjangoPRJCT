from django.contrib import admin

from .models import Produk


@admin.register(Produk)
class ProdukAdmin(admin.ModelAdmin):
    # Kolom yang ditampilkan pada daftar produk di Django Admin.
    list_display = ('nama', 'harga', 'stok', 'dibuat_pada')
    # Kolom nama dapat dicari melalui kotak pencarian di halaman admin.
    search_fields = ('nama',)
