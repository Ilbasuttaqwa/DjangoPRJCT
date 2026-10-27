from django.apps import AppConfig


class ProdukConfig(AppConfig):
    # Gunakan bilangan besar untuk primary key otomatis model.
    default_auto_field = 'django.db.models.BigAutoField'
    # Nama package aplikasi; Django memakai ini untuk menemukan model dan file.
    name = 'produk'
    # Nama yang lebih ramah untuk tampilan administrasi Django.
    verbose_name = 'Produk'
