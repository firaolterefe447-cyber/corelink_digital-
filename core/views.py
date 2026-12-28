from django.shortcuts import render
from .models import Client
from talent.models import Talent

def index(request):
    clients = Client.objects.all()
    talents = Talent.objects.all()[:4]
    return render(request, 'core/index.html', {'clients': clients, 'talents': talents})

def services(request):
    return render(request, 'core/services.html')

def about(request):
    return render(request, 'core/about.html')

def pricing(request):
    return render(request, 'core/pricing.html')

def contact(request):
    return render(request, 'core/contact.html')
