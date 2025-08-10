from django.urls import path
from . import views

urlpatterns = [
    path('', views.place_order, name='place_order'),  # ← Root URL goes to order form
    path('order/', views.place_order, name='place_order_alt'),  # Optional alias
    path('order/success/', views.order_success, name='order_success'),
    path('contact/', views.contact, name='contact'),
    path('contact/success/', views.contact_success, name='contact_success'),
]
