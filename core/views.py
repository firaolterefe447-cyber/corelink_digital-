from django.shortcuts import render
from .models import Client, Contact
from talent.models import Talent

def index(request):
    clients = Client.objects.all()
    talents = Talent.objects.all()[:4]
    return render(request, 'core/index.html', {'clients': clients, 'talents': talents})

def services(request):
    return render(request, 'core/services.html')

def service_social(request):
    return render(request, 'core/service_social.html')

def service_ads(request):
    return render(request, 'core/service_ads.html')

def service_seo(request):
    return render(request, 'core/service_seo.html')

def service_sales(request):
    return render(request, 'core/service_sales.html')

def about(request):
    return render(request, 'core/about.html')

def pricing(request):
    return render(request, 'core/pricing.html')

def contact(request):
    if request.method == 'POST':
        name_role = request.POST.get('name_role')
        company_link = request.POST.get('company_link')
        phone = request.POST.get('phone')
        goal = request.POST.get('goal')
        
        Contact.objects.create(
            name_role=name_role,
            company_link=company_link,
            phone=phone,
            goal=goal
        )
        
        return render(request, 'core/contact.html', {'success': True})
    
    return render(request, 'core/contact.html')
