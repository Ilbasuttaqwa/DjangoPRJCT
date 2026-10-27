from django import forms

from .models import Produk


class ProdukForm(forms.ModelForm):
    """Form yang menghubungkan input HTML dengan validasi model Produk."""

    class Meta:
        # ModelForm membangun field form dari definisi model yang dipilih.
        model = Produk
        # Hanya field ini yang boleh dikirim dari form; id dan waktu dibuat
        # dikelola oleh Django, bukan diisi langsung oleh pengguna.
        fields = ['nama', 'deskripsi', 'harga', 'stok']
        # Widget mengatur tampilan HTML dan petunjuk input di browser.
        # Validasi server tetap dilakukan oleh Django, bukan hanya atribut HTML.
        widgets = {
            'deskripsi': forms.Textarea(attrs={'rows': 4}),
            'harga': forms.NumberInput(attrs={'min': '0', 'step': '0.01'}),
            'stok': forms.NumberInput(attrs={'min': '0', 'step': '1'}),
        }
