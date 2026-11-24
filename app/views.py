from django.shortcuts import render, HttpResponse
from .models import Product 

def home(request):
    return render(request, 'home.html')

def products(request):
    items = Product.objects.all()
    return render(request, 'products.html', {'products': items})