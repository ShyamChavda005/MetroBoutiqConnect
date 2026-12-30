from django.urls import path

from apps.core import views

urlpatterns = [
    path('', views.home, name='home'),
    path('about/', views.about, name='about'),
    path('store-info/', views.store_info, name='store_info'),
    path('contact/', views.contact, name='contact'),
    path('search/', views.search, name='search'),
    path('costumes/', views.costumes, name='costumes'),
    path('wigs/', views.wigs, name='wigs'),
    path('lingerie/', views.lingerie, name='lingerie'),
    path('accessories/', views.accessories, name='accessories'),
    path('shoes/', views.shoes, name='shoes'),
]
