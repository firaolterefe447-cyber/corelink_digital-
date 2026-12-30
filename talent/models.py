from django.db import models


class Talent(models.Model):
    name = models.CharField(max_length=200)
    title = models.CharField(max_length=200)
    image = models.ImageField(upload_to='talent_images/')
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    def __str__(self):
        return self.name


class TalentWork(models.Model):
    talent = models.ForeignKey(Talent, on_delete=models.CASCADE, related_name='works')
    title = models.CharField(max_length=200)
    description = models.TextField()
    image = models.ImageField(upload_to='talent_works/')
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    def __str__(self):
        return f"{self.talent.name} - {self.title}"


class TalentOnboarding(models.Model):
    """
    Talent Pool Onboarding Model - Compliant with Ethiopian Electronic Signature Proclamation No. 1072/2018
    and Personal Data Protection Proclamation No. 1321/2024
    """
    STATUS_CHOICES = [
        ('pending', 'Pending Review'),
        ('approved', 'Approved'),
        ('rejected', 'Rejected'),
        ('withdrawn', 'Withdrawn'),
    ]

    # Personal Information
    full_name = models.CharField(max_length=255, verbose_name="Full Legal Name")
    email = models.EmailField(verbose_name="Professional Email Address")
    phone_number = models.CharField(max_length=20, verbose_name="Primary Phone Number")
    
    # Professional Links
    corelink_profile = models.URLField(blank=True, verbose_name="CoreLink Profile URL")
    linkedin_profile = models.URLField(blank=True, verbose_name="LinkedIn Profile URL")
    portfolio_link = models.URLField(blank=True, verbose_name="Portfolio/Behance URL")
    
    # CV Upload
    cv_file = models.FileField(upload_to='talent_cvs/', verbose_name="CV/Resume (PDF)")
    
    # Legal Consent & Electronic Signature Tracking
    consent_terms = models.BooleanField(default=False, verbose_name="Consent to Terms of Participation")
    consent_privacy = models.BooleanField(default=False, verbose_name="Consent to Privacy Policy")
    consent_media_release = models.BooleanField(default=False, verbose_name="Consent to Media Release")
    consent_non_circumvention = models.BooleanField(default=False, verbose_name="Consent to Non-Circumvention Clause")
    consent_revenue_share = models.BooleanField(default=False, verbose_name="Consent to 40% Revenue Share Structure")
    
    # Electronic Signature Data (Proclamation No. 1072/2018 Compliance)
    consent_timestamp = models.DateTimeField(auto_now_add=True, verbose_name="Digital Consent Timestamp")
    ip_address = models.GenericIPAddressField(null=True, blank=True, verbose_name="IP Address at Consent")
    user_agent = models.TextField(blank=True, verbose_name="Browser/User Agent")
    
    # Data Verification
    data_accuracy_warranty = models.BooleanField(default=False, verbose_name="Warranty of Data Accuracy")
    nda_compliance_warranty = models.BooleanField(default=False, verbose_name="NDA Compliance Warranty")
    
    # Admin Review
    status = models.CharField(max_length=20, choices=STATUS_CHOICES, default='pending', verbose_name="Application Status")
    admin_notes = models.TextField(blank=True, verbose_name="Admin Review Notes")
    reviewed_at = models.DateTimeField(null=True, blank=True, verbose_name="Review Date")
    reviewed_by = models.CharField(max_length=255, blank=True, verbose_name="Reviewed By")
    
    # Audit Trail
    created_at = models.DateTimeField(auto_now_add=True, verbose_name="Application Submitted")
    updated_at = models.DateTimeField(auto_now=True, verbose_name="Last Updated")
    
    class Meta:
        verbose_name = "Talent Onboarding Application"
        verbose_name_plural = "Talent Onboarding Applications"
        ordering = ['-created_at']
    
    def __str__(self):
        return f"{self.full_name} - {self.status}"
    
    def get_full_consent_timestamp(self):
        """Returns formatted timestamp for legal documentation"""
        if self.consent_timestamp:
            return self.consent_timestamp.strftime("%Y-%m-%d %H:%M:%S UTC")
        return "N/A"
