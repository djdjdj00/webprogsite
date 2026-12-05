from django.http import HttpResponse, JsonResponse
from django.shortcuts import render

def greet(request,name):
    return HttpResponse(f"hello,{name.capitalize()}")

def index_view(request):
    return render(request,'index.html')

#def index_view(request):
 #   return HttpResponse('<h1>home page!!<h1>')


def about_view(request):
    return render(request,'about.html')

#def about_view(request):
 #   return HttpResponse('<h1>about page!!<h1>')

def contact_view(request):
    return render(request,'contact.html')

#def contact_view(request):
 #   return HttpResponse('<h1>contact page!!<h1>')
