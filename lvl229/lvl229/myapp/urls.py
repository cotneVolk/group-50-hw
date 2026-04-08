from django.urls import path
from . import views

urlpatterns = [
    path("67/", views.load, name="67"),
]