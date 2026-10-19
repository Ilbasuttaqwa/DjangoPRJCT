from django.urls import reverse_lazy
from django.views.generic import CreateView, DeleteView, ListView, UpdateView

from .forms import ProdukForm
from .models import Produk


class ProdukListView(ListView):
    model = Produk
    template_name = 'produk/produk_list.html'
    context_object_name = 'produk_list'


class ProdukCreateView(CreateView):
    model = Produk
    form_class = ProdukForm
    template_name = 'produk/produk_form.html'
    success_url = reverse_lazy('produk:daftar')
    extra_context = {'judul_halaman': 'Tambah Produk'}


class ProdukUpdateView(UpdateView):
    model = Produk
    form_class = ProdukForm
    template_name = 'produk/produk_form.html'
    success_url = reverse_lazy('produk:daftar')
    extra_context = {'judul_halaman': 'Ubah Produk'}


class ProdukDeleteView(DeleteView):
    model = Produk
    template_name = 'produk/produk_confirm_delete.html'
    success_url = reverse_lazy('produk:daftar')
