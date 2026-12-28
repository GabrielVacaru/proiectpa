from django.shortcuts import render, HttpResponse
from .models import Product 

def home(request):
    return render(request, 'home.html')

def products(request):
    products = Product.objects.all()

    search = request.GET.get('search', '')

    if search:
        products = products.filter(name__icontains=search)

    # sortare dupa coloane
    sort = request.GET.get('sort', 'name')
    direction = request.GET.get('direction', 'asc')
    if direction not in ['asc', 'desc']:
        direction = 'asc'

    allowed_sort_fields = [
        'name',
        'category__name',
        'quantity',
        'unit',
        'min_quantity',
        'updated_at'
    ]

    if sort not in allowed_sort_fields:
        sort = 'name'

    if direction == 'desc':
        sort = '-' + sort

    products = products.order_by(sort)

    return render(request, 'products.html', {
        'products': products,
        'search': search,
        'sort': request.GET.get('sort', 'name'),
        'direction': direction
    })

def receptie(request):
    return render(request, 'receptie.html')

def inventar(request):
    return render(request, 'inventar.html')

def rapoarte(request):
    return render(request, 'rapoarte.html')


# formulare

from django.shortcuts import render, redirect, get_object_or_404
from .forms import ProductForm

def add_product(request):

    if request.method == 'POST':
        form = ProductForm(request.POST)

        if form.is_valid():
            form.save()
            return redirect('products')

    else:
        form = ProductForm()

    return render(request, 'add_product.html', {
        'form': form
    })

def delete_product(request, product_id):
    if request.method == 'POST':
        product = get_object_or_404(Product, id=product_id)
        product.delete()

    return redirect('products')
