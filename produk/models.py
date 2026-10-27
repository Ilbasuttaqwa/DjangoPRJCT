from django.core.validators import MinValueValidator
from django.db import models


class Produk(models.Model):
    """Representasi satu produk yang disimpan dalam database."""

    # CharField menyimpan teks pendek dan membatasi panjang nama.
    nama = models.CharField('nama produk', max_length=150)
    # blank=True membuat deskripsi boleh dikosongkan pada form.
    deskripsi = models.TextField('deskripsi', blank=True)
    # DecimalField menjaga ketepatan nilai uang; validator menolak harga negatif
    # saat model divalidasi (misalnya oleh ModelForm).
    harga = models.DecimalField(
        'harga',
        max_digits=12,
        decimal_places=2,
        validators=[MinValueValidator(0)],
    )
    # PositiveIntegerField menyimpan jumlah stok bulat yang tidak negatif.
    stok = models.PositiveIntegerField('stok', default=0)
    # Waktu diisi otomatis satu kali ketika record pertama kali dibuat.
    dibuat_pada = models.DateTimeField('dibuat pada', auto_now_add=True)

    class Meta:
        # Urutkan hasil query produk berdasarkan nama secara default.
        ordering = ['nama']
        # Label tunggal dan jamak untuk tampilan Django Admin.
        verbose_name = 'produk'
        verbose_name_plural = 'produk'

    def __str__(self):
        # Representasi yang mudah dibaca, misalnya di Admin dan shell Django.
        return self.nama
