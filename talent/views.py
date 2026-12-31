from django.shortcuts import render, redirect
from django.http import HttpResponse
from django.contrib import messages
from django.utils import timezone
from django.conf import settings
import os
import hashlib
from .models import Talent, TalentWork, TalentOnboarding
from .forms import TalentOnboardingForm, LegalConsentForm


def compute_document_hash(template_path):
    """
    Compute SHA-256 hash of a template file for legal document version control.
    Returns hex string of hash or None if file not found.
    """
    try:
        # Get absolute path to template
        template_full_path = os.path.join(settings.BASE_DIR, template_path)
        if os.path.exists(template_full_path):
            with open(template_full_path, 'r', encoding='utf-8') as f:
                content = f.read()
            return hashlib.sha256(content.encode('utf-8')).hexdigest()
    except Exception:
        pass
    return None


def talent_list(request):
    talents = Talent.objects.all()
    return render(request, 'talent/talent_list.html', {'talents': talents})


def talent_detail(request, talent_id):
    talent = Talent.objects.get(id=talent_id)
    return render(request, 'talent/talent_detail.html', {'talent': talent})


def talent_work_detail(request, work_id):
    work = TalentWork.objects.get(id=work_id)
    return render(request, 'talent/talent_work_detail.html', {'work': work})


def talent_join(request):
    """
    Talent Pool Onboarding - /join endpoint
    Handles signup form with click-wrap legal consent
    Compliant with Ethiopian Electronic Signature Proclamation No. 1072/2018
    """
    # Compute current document hashes for legal proof
    terms_hash = compute_document_hash('talent/templates/talent/talent_terms.html')
    privacy_hash = compute_document_hash('talent/templates/talent/talent_privacy.html')
    
    if request.method == 'POST':
        form = TalentOnboardingForm(request.POST, request.FILES)
        consent_form = LegalConsentForm(request.POST)
        
        if form.is_valid() and consent_form.is_valid():
            # Create the onboarding record
            onboarding = form.save(commit=False)
            
            # Capture electronic signature data
            onboarding.consent_terms = consent_form.cleaned_data['consent_terms']
            onboarding.consent_privacy = consent_form.cleaned_data['consent_privacy']
            # Auto-set other consents to True since they're covered in Terms
            onboarding.consent_media_release = True
            onboarding.consent_non_circumvention = True
            onboarding.consent_revenue_share = True
            onboarding.data_accuracy_warranty = True
            onboarding.nda_compliance_warranty = True
            
            # Capture IP address and user agent for audit trail
            x_forwarded_for = request.META.get('HTTP_X_FORWARDED_FOR')
            if x_forwarded_for:
                onboarding.ip_address = x_forwarded_for.split(',')[0]
            else:
                onboarding.ip_address = request.META.get('REMOTE_ADDR')
            onboarding.user_agent = request.META.get('HTTP_USER_AGENT', '')[:500]
            
            # Store document hashes for legal version control
            onboarding.terms_document_hash = terms_hash
            onboarding.privacy_document_hash = privacy_hash
            
            # Store consent agreement snapshot (key terms agreed to)
            consent_snapshot = f"Terms Hash: {terms_hash}\nPrivacy Hash: {privacy_hash}\nConsent Timestamp: {timezone.now()}\nConsents: Terms={onboarding.consent_terms}, Privacy={onboarding.consent_privacy}, MediaRelease={onboarding.consent_media_release}, NonCircumvention={onboarding.consent_non_circumvention}, RevenueShare={onboarding.consent_revenue_share}"
            onboarding.consent_agreement_snapshot = consent_snapshot
            
            # Generate cryptographic fingerprint for tamper-proof consent proof
            onboarding.save()  # Save first to get timestamp
            onboarding.consent_fingerprint = onboarding.generate_consent_fingerprint()
            onboarding.save()  # Save again to store fingerprint
            
            messages.success(request, 'Your application has been submitted successfully. We will review your profile and contact you shortly.')
            return redirect('join_success')
    else:
        form = TalentOnboardingForm()
        consent_form = LegalConsentForm()
    
    return render(request, 'talent/talent_join.html', {
        'form': form,
        'consent_form': consent_form,
        'terms_hash': terms_hash,
        'privacy_hash': privacy_hash,
    })


def talent_join_success(request):
    """Success page after successful onboarding submission"""
    return render(request, 'talent/talent_join_success.html')


def talent_terms(request):
    """Terms of Participation page"""
    return render(request, 'talent/talent_terms.html')


def talent_privacy(request):
    """Privacy Policy page"""
    return render(request, 'talent/talent_privacy.html')
