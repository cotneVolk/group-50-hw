from django.shortcuts import render
from django.http import HttpResponse
from django.template import loader

# Create your views here.
def aboutUs(req):
    aboutPage = loader.get_template("aboutUs.html")
    return HttpResponse(aboutPage.render())

def main(req):
    main = loader.get_template("index.html")
    return HttpResponse(main.render())

def help(req):
    help = loader.get_template("help.html")
    return HttpResponse(help.render())