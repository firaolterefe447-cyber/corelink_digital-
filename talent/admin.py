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
    list_display = ['full_name', 'email', 'phone_number', 'status', 'consent_timestamp', 'consent_integrity_status', 'created_at']
    list_filter = ['status', 'consent_timestamp', 'created_at']
    search_fields = ['full_name', 'email', 'phone_number']
    readonly_fields = [
        'consent_timestamp', 'ip_address', 'user_agent', 
        'terms_document_hash', 'privacy_document_hash', 
        'consent_agreement_snapshot', 'consent_fingerprint',
        'consent_integrity_status', 'consent_integrity_check',
        'created_at', 'updated_at'
    ]
    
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
            'fields': (
                'consent_timestamp', 
                'ip_address', 
                'user_agent',
                'terms_document_hash',
                'privacy_document_hash',
                'consent_fingerprint',
                'consent_integrity_status',
                'consent_integrity_check'
            ),
            'classes': ('collapse',)
        }),
        ('Consent Agreement Snapshot', {
            'fields': ('consent_agreement_snapshot',),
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
    
    def consent_integrity_status(self, obj):
        """Display consent integrity status with color coding"""
        if not obj.consent_fingerprint:
            return '<span style="color: orange;">⚠️ No Fingerprint</span>'
        if obj.verify_consent_integrity():
            return '<span style="color: green;">✅ Verified</span>'
        return '<span style="color: red;">❌ Tampered</span>'
    consent_integrity_status.short_description = 'Consent Integrity'
    consent_integrity_status.allow_tags = True
    
    def consent_integrity_check(self, obj):
        """Display detailed integrity check result"""
        if not obj.consent_fingerprint:
            return 'No fingerprint stored - cannot verify integrity'
        is_valid = obj.verify_consent_integrity()
        current_fingerprint = obj.generate_consent_fingerprint()
        if is_valid:
            return f'✓ Valid - Fingerprint matches\nStored: {obj.consent_fingerprint[:32]}...'
        else:
            return f'✗ Invalid - Data has been modified\nStored: {obj.consent_fingerprint[:32]}...\nCurrent: {current_fingerprint[:32]}...'
    consent_integrity_check.short_description = 'Integrity Verification'
    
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
