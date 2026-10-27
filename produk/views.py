from django.urls import reverse_lazy
from django.views.generic import CreateView, DeleteView, ListView, UpdateView

from .forms import ProdukForm
from .models import Produk


class ProdukListView(ListView):
    """Mengambil daftar produk dan mengirimkannya ke template."""

    model = Produk
    template_name = 'produk/produk_list.html'
    context_object_name = 'produk_list'


class ProdukCreateView(CreateView):
    """Menampilkan form kosong lalu membuat produk setelah form valid."""

    model = Produk
    form_class = ProdukForm
    template_name = 'produk/produk_form.html'
    # Setelah berhasil disimpan, pengguna kembali ke daftar produk.
    success_url = reverse_lazy('produk:daftar')
    # Context tambahan dipakai template untuk judul halaman.
    extra_context = {'judul_halaman': 'Tambah Produk'}


class ProdukUpdateView(UpdateView):
    """Memuat produk berdasarkan primary key lalu menyimpan perubahannya."""

    model = Produk
    form_class = ProdukForm
    template_name = 'produk/produk_form.html'
    success_url = reverse_lazy('produk:daftar')
    # Template form yang sama dipakai untuk tambah dan ubah.
    extra_context = {'judul_halaman': 'Ubah Produk'}


class ProdukDeleteView(DeleteView):
    """Meminta konfirmasi lalu menghapus produk setelah POST."""

    model = Produk
    template_name = 'produk/produk_confirm_delete.html'
    # reverse_lazy menunda pencarian URL sampai konfigurasi URL siap dimuat.
    success_url = reverse_lazy('produk:daftar')
