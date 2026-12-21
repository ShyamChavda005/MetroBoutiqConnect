from django.urls import path

from apps.categories import views

urlpatterns = [
    path('', views.index, name='categories_index')
]