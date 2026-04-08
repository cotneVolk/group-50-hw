from django.urls import path
from . import views

urlpatterns = [
    path("", views.goa_list),
]