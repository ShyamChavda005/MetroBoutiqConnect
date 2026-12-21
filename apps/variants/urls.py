from django.urls import path

from apps.variants import views

urlpatterns = [
    path('', views.index, name='variants_index')
]