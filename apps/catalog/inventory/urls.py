from django.urls import path

from apps.catalog.inventory import views

urlpatterns = [
    path('', views.index, name='inventory_index')
]