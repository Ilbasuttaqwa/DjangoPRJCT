from django.urls import path

from . import views

app_name = 'produk'

# Nama URL menjadi namespace untuk reverse() dan tag {% url %}, sehingga link
# tidak perlu menulis path secara hard-coded di view atau template.
urlpatterns = [
    # .as_view() mengubah class-based view menjadi fungsi yang menerima request.
    # Daftar data: GET /
    path('', views.ProdukListView.as_view(), name='daftar'),
    # Form tambah: GET menampilkan form, POST memvalidasi dan menyimpan produk.
    path('tambah/', views.ProdukCreateView.as_view(), name='tambah'),
    # pk adalah primary key produk yang akan dimuat untuk proses perubahan.
    path('<int:pk>/ubah/', views.ProdukUpdateView.as_view(), name='ubah'),
    # pk menentukan produk yang ditampilkan pada halaman konfirmasi hapus.
    path('<int:pk>/hapus/', views.ProdukDeleteView.as_view(), name='hapus'),
]
