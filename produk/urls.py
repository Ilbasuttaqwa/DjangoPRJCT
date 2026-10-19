from django.urls import path

from . import views

app_name = 'produk'

urlpatterns = [
    path('', views.ProdukListView.as_view(), name='daftar'),
    path('tambah/', views.ProdukCreateView.as_view(), name='tambah'),
    path('<int:pk>/ubah/', views.ProdukUpdateView.as_view(), name='ubah'),
    path('<int:pk>/hapus/', views.ProdukDeleteView.as_view(), name='hapus'),
]
