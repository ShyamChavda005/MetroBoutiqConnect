from django.urls import path

from apps.catalog.variants import views

urlpatterns = [
    path('', views.index, name='variants_index')
]