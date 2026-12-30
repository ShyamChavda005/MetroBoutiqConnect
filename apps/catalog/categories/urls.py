from django.urls import path

from apps.catalog.categories import views

urlpatterns = [
    path('', views.index, name='categories_index')
]