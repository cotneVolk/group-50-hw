from django.shortcuts import render
from .models import GOA,mentors

def load(request):
    all_mentors = mentors.objects.all()
    all_goa = GOA.objects.all()
    
    context = {
        'mentor': all_mentors,
        'GOA': all_goa
    }
    
    return render(request, 'index.html', context)