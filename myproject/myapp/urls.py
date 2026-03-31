from django.urls import path
from . import views

urlpatterns = [
    path('', views.index),  # Map the root URL to the home view
]