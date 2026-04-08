from django.urls import path
from .import views

urlpatterns = [
    path("aboutUs/", views.aboutUs, name="aboutUs"),
    path("", views.main, name="main"),
    path("help/", views.help, name="help")
]