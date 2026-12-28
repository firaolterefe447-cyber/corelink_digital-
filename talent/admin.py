from django.contrib import admin
from .models import Talent, TalentWork


@admin.register(Talent)
class TalentAdmin(admin.ModelAdmin):
    list_display = ['name', 'title', 'created_at']
    list_filter = ['created_at']
    search_fields = ['name', 'title']


@admin.register(TalentWork)
class TalentWorkAdmin(admin.ModelAdmin):
    list_display = ['title', 'talent', 'created_at']
    list_filter = ['talent', 'created_at']
    search_fields = ['title', 'description']
