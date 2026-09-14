from django import forms
from .models import Garment, Sale, Purchase


class GarmentForm(forms.ModelForm):
    class Meta:
        model  = Garment
        fields = ['name', 'category', 'size', 'color', 'quantity', 'price', 'supplier', 'description', 'image']
        widgets = {
            'name':        forms.TextInput(attrs={'class': 'form-control', 'placeholder': 'Enter garment name'}),
            'category':    forms.Select(attrs={'class': 'form-control'}),
            'size':        forms.Select(attrs={'class': 'form-control'}),
            'color':       forms.TextInput(attrs={'class': 'form-control', 'placeholder': 'e.g., Red, Blue, Black'}),
            'quantity':    forms.NumberInput(attrs={'class': 'form-control', 'min': '0', 'placeholder': 'Initial quantity'}),
            'price':       forms.NumberInput(attrs={'class': 'form-control', 'min': '0', 'step': '0.01', 'placeholder': 'Price in Rs'}),
            'supplier':    forms.TextInput(attrs={'class': 'form-control', 'placeholder': 'Supplier name (optional)'}),
            'description': forms.Textarea(attrs={'class': 'form-control', 'rows': 3, 'placeholder': 'Product description (optional)'}),
            'image':       forms.FileInput(attrs={'class': 'form-control', 'accept': 'image/*'}),
        }

    def clean(self):
        cleaned_data = super().clean()
        quantity = cleaned_data.get('quantity')
        price = cleaned_data.get('price')
        
        if quantity is not None and quantity < 0:
            raise forms.ValidationError('Quantity cannot be negative.')
        
        if price is not None and price < 0:
            raise forms.ValidationError('Price cannot be negative.')
        
        return cleaned_data


class SaleForm(forms.ModelForm):
    garment = forms.ModelChoiceField(
        queryset=Garment.objects.all(),
        empty_label="-- Select Garment --",
        widget=forms.Select(attrs={'class': 'form-control'}),
        label='Garment'
    )

    class Meta:
        model  = Sale
        fields = ['garment', 'quantity_sold', 'sale_price', 'customer_name']
        widgets = {
            'quantity_sold': forms.NumberInput(attrs={'class': 'form-control', 'min': '1', 'placeholder': 'Quantity sold'}),
            'sale_price':    forms.NumberInput(attrs={'class': 'form-control', 'min': '0', 'step': '0.01', 'placeholder': 'Sale price per unit in Rs'}),
            'customer_name': forms.TextInput(attrs={'class': 'form-control', 'placeholder': 'Customer name (optional)'}),
        }

    def __init__(self, *args, **kwargs):
        user = kwargs.pop('user', None)
        super().__init__(*args, **kwargs)
        if user:
            self.fields['garment'].queryset = Garment.objects.filter(owner=user)

    def clean(self):
        cleaned_data = super().clean()
        quantity_sold = cleaned_data.get('quantity_sold')
        sale_price = cleaned_data.get('sale_price')
        
        if quantity_sold is not None and quantity_sold <= 0:
            raise forms.ValidationError('Quantity must be greater than 0.')
        
        if sale_price is not None and sale_price < 0:
            raise forms.ValidationError('Price cannot be negative.')
        
        return cleaned_data


class PurchaseForm(forms.ModelForm):
    garment = forms.ModelChoiceField(
        queryset=Garment.objects.all(),
        empty_label="-- Select Garment --",
        widget=forms.Select(attrs={'class': 'form-control'}),
        label='Garment'
    )

    class Meta:
        model  = Purchase
        fields = ['garment', 'quantity_bought', 'purchase_price', 'supplier_name']
        widgets = {
            'quantity_bought': forms.NumberInput(attrs={'class': 'form-control', 'min': '1', 'placeholder': 'Quantity purchased'}),
            'purchase_price':  forms.NumberInput(attrs={'class': 'form-control', 'min': '0', 'step': '0.01', 'placeholder': 'Purchase price per unit in Rs'}),
            'supplier_name':   forms.TextInput(attrs={'class': 'form-control', 'placeholder': 'Supplier name (optional)'}),
        }

    def __init__(self, *args, **kwargs):
        user = kwargs.pop('user', None)
        super().__init__(*args, **kwargs)
        if user:
            self.fields['garment'].queryset = Garment.objects.filter(owner=user)

    def clean(self):
        cleaned_data = super().clean()
        quantity_bought = cleaned_data.get('quantity_bought')
        purchase_price = cleaned_data.get('purchase_price')
        
        if quantity_bought is not None and quantity_bought <= 0:
            raise forms.ValidationError('Quantity must be greater than 0.')
        
        if purchase_price is not None and purchase_price < 0:
            raise forms.ValidationError('Price cannot be negative.')
        
        return cleaned_data