from django.urls import path

from apps.wishlist import views

urlpatterns = [
    path('', views.index, name='wishlist_index')
]