from django.http import HttpResponse

def home(request):
    return HttpResponse('Привет, Мир!')
from django.shortcuts import render

from django.shortcuts import render

def home(request):
    return render(request, 'pages/static_handler.html')


# Create your views here.
