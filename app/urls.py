from django.urls import path
from . import views

urlpatterns = [
    path('', views.home, name='home'),
    path('products/', views.products, name='products'),
    path('receptie/', views.receptie, name='receptie'),
    path('inventar/', views.inventar, name='inventar'),
    path('rapoarte/', views.rapoarte, name='rapoarte'),
    path('products/', views.products, name='products'),
    path('products/add/', views.add_product, name='add_product'),
    path('products/delete/<int:product_id>/', views.delete_product, name='delete_product'),
]