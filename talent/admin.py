from django.contrib import admin
from .models import Talent, TalentWork, TalentOnboarding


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


@admin.register(TalentOnboarding)
class TalentOnboardingAdmin(admin.ModelAdmin):
    list_display = ['full_name', 'email', 'phone_number', 'status', 'consent_timestamp', 'created_at']
    list_filter = ['status', 'consent_timestamp', 'created_at']
    search_fields = ['full_name', 'email', 'phone_number']
    readonly_fields = ['consent_timestamp', 'ip_address', 'user_agent', 'created_at', 'updated_at']
    
    fieldsets = (
        ('Personal Information', {
            'fields': ('full_name', 'email', 'phone_number')
        }),
        ('Professional Links', {
            'fields': ('corelink_profile', 'linkedin_profile', 'portfolio_link')
        }),
        ('CV Upload', {
            'fields': ('cv_file',)
        }),
        ('Legal Consent & Electronic Signature', {
            'fields': (
                'consent_terms',
                'consent_privacy',
                'consent_media_release',
                'consent_non_circumvention',
                'consent_revenue_share',
                'data_accuracy_warranty',
                'nda_compliance_warranty'
            )
        }),
        ('Electronic Signature Audit Trail (Proclamation No. 1072/2018)', {
            'fields': ('consent_timestamp', 'ip_address', 'user_agent'),
            'classes': ('collapse',)
        }),
        ('Admin Review', {
            'fields': ('status', 'admin_notes', 'reviewed_at', 'reviewed_by')
        }),
        ('Audit Trail', {
            'fields': ('created_at', 'updated_at'),
            'classes': ('collapse',)
        }),
    )
    
    actions = ['approve_applications', 'reject_applications']
    
    def approve_applications(self, request, queryset):
        from django.utils import timezone
        count = queryset.update(status='approved', reviewed_at=timezone.now(), reviewed_by=request.user.username)
        self.message_user(request, f'{count} application(s) approved successfully.')
    approve_applications.short_description = 'Approve selected applications'
    
    def reject_applications(self, request, queryset):
        from django.utils import timezone
        count = queryset.update(status='rejected', reviewed_at=timezone.now(), reviewed_by=request.user.username)
        self.message_user(request, f'{count} application(s) rejected successfully.')
    reject_applications.short_description = 'Reject selected applications'
