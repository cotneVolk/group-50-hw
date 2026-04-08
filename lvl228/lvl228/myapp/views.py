from django.shortcuts import render
from .models import GOA

def goa_list(request):
    students = GOA.objects.all()
    return render(request, "index.html", {"students": students})