from django.urls import path
from . import views

urlpatterns = [
    path('', views.home, name='home'),
    path('products/', views.products, name='products'),
    path('receptie/', views.receptie, name='receptie'),
    path('inventar/', views.inventar, name='inventar'),
    path('consum/', views.consum, name='consum')
]