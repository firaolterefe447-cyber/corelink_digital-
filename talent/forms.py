from django import forms
from .models import TalentOnboarding


class TalentOnboardingForm(forms.ModelForm):
    """
    Talent Pool Onboarding Form with Click-Wrap Legal Consent
    Compliant with Ethiopian Electronic Signature Proclamation No. 1072/2018
    """
    
    class Meta:
        model = TalentOnboarding
        fields = [
            'full_name',
            'email',
            'phone_number',
            'corelink_profile',
            'linkedin_profile',
            'portfolio_link',
            'cv_file',
        ]
        widgets = {
            'full_name': forms.TextInput(attrs={
                'class': 'form-input',
                'placeholder': 'Enter your full legal name'
            }),
            'email': forms.EmailInput(attrs={
                'class': 'form-input',
                'placeholder': 'your.email@example.com'
            }),
            'phone_number': forms.TextInput(attrs={
                'class': 'form-input',
                'placeholder': '+251 9XX XXX XXX'
            }),
            'corelink_profile': forms.URLInput(attrs={
                'class': 'form-input',
                'placeholder': 'https://corelink.et/your-profile'
            }),
            'linkedin_profile': forms.URLInput(attrs={
                'class': 'form-input',
                'placeholder': 'https://linkedin.com/in/your-profile'
            }),
            'portfolio_link': forms.URLInput(attrs={
                'class': 'form-input',
                'placeholder': 'https://behance.net/your-portfolio'
            }),
            'cv_file': forms.FileInput(attrs={
                'class': 'form-input',
                'accept': '.pdf,.doc,.docx'
            }),
        }
    
    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        self.fields['cv_file'].required = True
        self.fields['full_name'].required = True
        self.fields['email'].required = True
        self.fields['phone_number'].required = True
    
    def clean_cv_file(self):
        cv_file = self.cleaned_data.get('cv_file')
        if cv_file:
            # Check file size (max 10MB)
            if cv_file.size > 10 * 1024 * 1024:
                raise forms.ValidationError('CV file size must not exceed 10MB.')
            # Check file extension
            valid_extensions = ['.pdf', '.doc', '.docx']
            import os
            ext = os.path.splitext(cv_file.name)[1].lower()
            if ext not in valid_extensions:
                raise forms.ValidationError('CV must be in PDF, DOC, or DOCX format.')
        return cv_file


class LegalConsentForm(forms.Form):
    """
    Click-Wrap Legal Consent Form
    Captures explicit consent for all legal agreements
    """
    consent_terms = forms.BooleanField(
        required=True,
        label="I have read, understood, and agree to the CoreLink Digital Talent Pool Terms of Participation",
        widget=forms.CheckboxInput(attrs={'class': 'form-check-input'})
    )
    consent_privacy = forms.BooleanField(
        required=True,
        label="I have read, understood, and agree to the CoreLink Digital Privacy Policy",
        widget=forms.CheckboxInput(attrs={'class': 'form-check-input'})
    )
