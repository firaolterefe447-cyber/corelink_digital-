from django.urls import path
from . import views

urlpatterns = [
    path('', views.index, name='index'),
    path('services/', views.services, name='services'),
    path('service-social/', views.service_social, name='service_social'),
    path('service-ads/', views.service_ads, name='service_ads'),
    path('service-seo/', views.service_seo, name='service_seo'),
    path('service-sales/', views.service_sales, name='service_sales'),
    path('about/', views.about, name='about'),
    path('pricing/', views.pricing, name='pricing'),
    path('contact/', views.contact, name='contact'),
]
