from django.urls import path

from apps.catalog.products import views

urlpatterns = [
    path('', views.index, name='products_index')
]