from django.urls import path

from apps.inventory import views

urlpatterns = [
    path('', views.index, name='inventory_index')
]