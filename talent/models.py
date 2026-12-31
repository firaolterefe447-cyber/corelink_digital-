from django.db import models
import hashlib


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
    
    # Document Version Control for Legal Proof
    terms_document_hash = models.CharField(max_length=64, blank=True, verbose_name="Terms Document SHA-256 Hash")
    privacy_document_hash = models.CharField(max_length=64, blank=True, verbose_name="Privacy Document SHA-256 Hash")
    consent_agreement_snapshot = models.TextField(blank=True, verbose_name="Consent Agreement Snapshot")
    consent_fingerprint = models.CharField(max_length=64, blank=True, verbose_name="Consent Fingerprint (SHA-256)")
    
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
    
    def generate_consent_fingerprint(self):
        """
        Generate cryptographic fingerprint of consent for legal proof.
        Combines: user identity + IP + timestamp + document hashes + consent states
        Returns SHA-256 hash as hex string.
        """
        fingerprint_data = f"{self.full_name}|{self.email}|{self.ip_address}|{self.consent_timestamp}|{self.terms_document_hash}|{self.privacy_document_hash}|{self.consent_terms}|{self.consent_privacy}|{self.consent_media_release}|{self.consent_non_circumvention}|{self.consent_revenue_share}"
        return hashlib.sha256(fingerprint_data.encode('utf-8')).hexdigest()
    
    def verify_consent_integrity(self):
        """
        Verify that the consent fingerprint matches current data.
        Returns True if data is unchanged since consent, False otherwise.
        """
        if not self.consent_fingerprint:
            return False
        return self.generate_consent_fingerprint() == self.consent_fingerprint
