from django.shortcuts import render
from django.http import HttpResponse
from django.template import loader
from . models import products

# Create your views here.
def main(req):
    context = {
        'products':products.objects.all().values()
    }
    template = loader.get_template('index.html')
    return HttpResponse(template.render(context, req))

def details(req, id):
    template = loader.get_template('details.html')
    context = {
        'product':products.objects.get(id=id)
    }
    return HttpResponse(template.render(context, req))