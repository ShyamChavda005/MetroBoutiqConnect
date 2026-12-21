from django.urls import path

from apps.promotions import views

urlpatterns = [
    path('', views.index, name='promotions_index')
]