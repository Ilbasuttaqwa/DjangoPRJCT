from django.core.validators import MinValueValidator
from django.db import models


class Produk(models.Model):
    nama = models.CharField('nama produk', max_length=150)
    deskripsi = models.TextField('deskripsi', blank=True)
    harga = models.DecimalField(
        'harga',
        max_digits=12,
        decimal_places=2,
        validators=[MinValueValidator(0)],
    )
    stok = models.PositiveIntegerField('stok', default=0)
    dibuat_pada = models.DateTimeField('dibuat pada', auto_now_add=True)

    class Meta:
        ordering = ['nama']
        verbose_name = 'produk'
        verbose_name_plural = 'produk'

    def __str__(self):
        return self.nama
