from django.urls import path

from apps.administration import views

urlpatterns = [
    path('', views.index, name='dashboard'),
]