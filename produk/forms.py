from django import forms

from .models import Produk


class ProdukForm(forms.ModelForm):
    class Meta:
        model = Produk
        fields = ['nama', 'deskripsi', 'harga', 'stok']
        widgets = {
            'deskripsi': forms.Textarea(attrs={'rows': 4}),
            'harga': forms.NumberInput(attrs={'min': '0', 'step': '0.01'}),
            'stok': forms.NumberInput(attrs={'min': '0', 'step': '1'}),
        }
