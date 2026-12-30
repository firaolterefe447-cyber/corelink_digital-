from django.contrib import admin
from .models import Client, Contact

@admin.register(Client)
class ClientAdmin(admin.ModelAdmin):
    list_display = ['name', 'website', 'created_at']
    list_filter = ['created_at']
    search_fields = ['name', 'description']

@admin.register(Contact)
class ContactAdmin(admin.ModelAdmin):
    list_display = ['name_role', 'company_link', 'phone', 'goal', 'created_at']
    list_filter = ['goal', 'created_at']
    search_fields = ['name_role', 'company_link', 'phone']
