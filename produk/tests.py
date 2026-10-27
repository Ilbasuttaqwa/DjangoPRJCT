from decimal import Decimal

from django.test import TestCase
from django.urls import reverse

from .models import Produk


class ProdukCrudTests(TestCase):
    """Tes integrasi ringan untuk alur CRUD melalui HTTP test client Django."""

    def test_daftar_produk(self):
        # Buat data awal agar daftar yang ditampilkan tidak kosong.
        produk = Produk.objects.create(nama='Kopi', harga=Decimal('25000.00'), stok=5)

        # reverse() membangun URL dari nama route, bukan string path manual.
        response = self.client.get(reverse('produk:daftar'))

        self.assertEqual(response.status_code, 200)
        self.assertContains(response, produk.nama)

    def test_tambah_produk(self):
        # POST mensimulasikan pengiriman form oleh browser.
        response = self.client.post(
            reverse('produk:tambah'),
            {'nama': 'Teh', 'deskripsi': 'Teh hijau', 'harga': '12000.00', 'stok': '10'},
        )

        self.assertRedirects(response, reverse('produk:daftar'))
        self.assertTrue(
            Produk.objects.filter(
                nama='Teh',
                harga=Decimal('12000.00'),
                stok=10,
            ).exists()
        )

    def test_ubah_produk(self):
        produk = Produk.objects.create(nama='Kopi', harga=Decimal('25000.00'), stok=5)

        response = self.client.post(
            reverse('produk:ubah', args=[produk.pk]),
            {'nama': 'Kopi Susu', 'deskripsi': '', 'harga': '30000.00', 'stok': '3'},
        )

        self.assertRedirects(response, reverse('produk:daftar'))
        # Objek yang sudah ada perlu dimuat ulang untuk membaca nilai database terbaru.
        produk.refresh_from_db()
        self.assertEqual(produk.nama, 'Kopi Susu')
        self.assertEqual(produk.harga, Decimal('30000.00'))
        self.assertEqual(produk.stok, 3)

    def test_hapus_produk_menggunakan_post(self):
        produk = Produk.objects.create(nama='Kopi', harga=Decimal('25000.00'), stok=5)
        delete_url = reverse('produk:hapus', args=[produk.pk])

        # GET hanya menampilkan halaman konfirmasi dan tidak boleh menghapus data.
        response = self.client.get(delete_url)
        self.assertEqual(response.status_code, 200)
        self.assertTrue(Produk.objects.filter(pk=produk.pk).exists())

        # Penghapusan dilakukan setelah konfirmasi dikirim dengan metode POST.
        response = self.client.post(delete_url)

        self.assertRedirects(response, reverse('produk:daftar'))
        self.assertFalse(Produk.objects.filter(pk=produk.pk).exists())
