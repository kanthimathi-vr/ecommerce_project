

# Register your models here.
from django.contrib import admin
from .models import Order, CustomerQuery

admin.site.register(Order)
admin.site.register(CustomerQuery)
