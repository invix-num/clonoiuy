from .models import Product
from django import forms

class ProductForm(forms.ModelForm):
    class Meta:
        model = Product
        fields = ['product_name', 'price', 'price', 'product_type', 'description', 'image']
        widgets = {
            'product_name': forms.TextInput(attrs={
                'class': 'border-2 border-gray-300 rounded-xl px-4 py-2 focus:border-mainPurple focus:ring-2 focus:ring-accentRed focus:ring-opacity-40 w-full'
            }),
            'description': forms.Textarea(attrs={
                'class': 'border-2 border-gray-300 rounded-xl px-4 py-2 focus:border-mainPurple focus:ring-2 focus:ring-accentRed focus:ring-opacity-40 w-full',
                'rows': 4
            }),
            'price': forms.NumberInput(attrs={
                'class': 'border-2 border-gray-300 rounded-xl px-4 py-2 focus:border-mainPurple focus:ring-2 focus:ring-accentRed focus:ring-opacity-40 w-full'
            }),
            'phone_number': forms.TextInput(attrs={
                'class': 'border-2 border-gray-300 rounded-xl px-4 py-2 focus:border-mainPurple focus:ring-2 focus:ring-accentRed focus:ring-opacity-40 w-full'
            }),
            'image': forms.ClearableFileInput(attrs={
                'class': 'border-2 border-gray-300 rounded-xl px-4 py-2 w-full'
            }),
        }
