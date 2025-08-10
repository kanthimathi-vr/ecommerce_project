

# Create your views here.
from django.shortcuts import render, redirect
from django.core.mail import send_mail
from django.conf import settings
from .forms import OrderForm, ContactForm

def place_order(request):
    if request.method == 'POST':
        form = OrderForm(request.POST)
        if form.is_valid():
            order = form.save()

            subject = f"Order Confirmation - Order #{order.id}"
            message = f"""
Hi {order.customer_name},

Thank you for your order!

Order ID: {order.id}
Total Amount: ${order.total_amount}

We’ll process your order soon.

- E-Commerce Team
"""
            send_mail(subject, message, settings.EMAIL_HOST_USER, [order.email])
            return redirect('order_success')
    else:
        form = OrderForm()
    return render(request, 'shop/place_order.html', {'form': form})

def contact(request):
    if request.method == 'POST':
        form = ContactForm(request.POST)
        if form.is_valid():
            query = form.save()

            subject = f"New Customer Query from {query.name}"
            message = f"""
Name: {query.name}
Email: {query.email}
Message:
{query.message}
"""
            send_mail(subject, message, settings.EMAIL_HOST_USER, [settings.ADMIN_EMAIL])
            return redirect('contact_success')
    else:
        form = ContactForm()
    return render(request, 'shop/contact.html', {'form': form})

def order_success(request):
    return render(request, 'shop/order_success.html')

def contact_success(request):
    return render(request, 'shop/contact_success.html')
