import django.core.validators
from django.db import migrations, models


# Migrasi awal ini membuat tabel Produk sesuai definisi model saat dibuat.
# File migrasi adalah riwayat skema database; perubahan berikutnya sebaiknya
# dibuat dengan perintah ``makemigrations``, bukan mengubah riwayat ini sembarang.
class Migration(migrations.Migration):
    initial = True

    dependencies = []

    operations = [
        migrations.CreateModel(
            name='Produk',
            fields=[
                (
                    'id',
                    models.BigAutoField(
                        auto_created=True,
                        primary_key=True,
                        serialize=False,
                        verbose_name='ID',
                    ),
                ),
                ('nama', models.CharField(max_length=150, verbose_name='nama produk')),
                ('deskripsi', models.TextField(blank=True, verbose_name='deskripsi')),
                (
                    'harga',
                    models.DecimalField(
                        decimal_places=2,
                        max_digits=12,
                        validators=[django.core.validators.MinValueValidator(0)],
                        verbose_name='harga',
                    ),
                ),
                ('stok', models.PositiveIntegerField(default=0, verbose_name='stok')),
                ('dibuat_pada', models.DateTimeField(auto_now_add=True, verbose_name='dibuat pada')),
            ],
            options={
                'verbose_name': 'produk',
                'verbose_name_plural': 'produk',
                'ordering': ['nama'],
            },
        ),
    ]
