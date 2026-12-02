from urllib.parse import urlparse
from django import forms
from .models import Feedback

def validate_safe_public_url(value: str):
    hostname = (urlparse(value).hostname or "").lower()
    blocked_hosts = {'169.254.169.254', 'metadata.google.internal', '0.0.0.0'}
    if hostname in blocked_hosts:
        raise forms.ValidationError(
            f"Заблоковано політикою безпеки (SSRF): хост {hostname} заборонено"
        )

class FeedbackForm(forms.ModelForm):
    class Meta:
        model = Feedback
        fields = ['name', 'email', 'message', 'phoneNumber', 'theme']
        widgets = {
            'tag_color': forms.ColorInput(),
        }

    def clean_url(self):
        url = self.cleaned_data.get('url', '')
        validate_safe_public_url(url)
        return url