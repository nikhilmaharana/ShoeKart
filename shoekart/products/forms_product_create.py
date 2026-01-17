from django import forms
from .models import Product, ProductImage

class ProductCreateForm(forms.ModelForm):
    class Meta:
        model = Product
        fields = [
            'name', 'slug', 'brand', 'category', 'description', 'price', 'stock',
            'color', 'gender', 'material', 'sizes', 'meta_description', 'available'
        ]

class ProductImageForm(forms.ModelForm):
    class Meta:
        model = ProductImage
        fields = ['image', 'alt_text', 'is_main']
