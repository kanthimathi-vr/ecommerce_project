from django import forms
from .models import Order, CustomerQuery

class OrderForm(forms.ModelForm):
    class Meta:
        model = Order
        fields = ['customer_name', 'email', 'total_amount']

class ContactForm(forms.ModelForm):
    class Meta:
        model = CustomerQuery
        fields = ['name', 'email', 'message']
