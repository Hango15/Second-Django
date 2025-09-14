from django import forms
from django.contrib.auth.forms import UserCreationForm
from django.contrib.auth import get_user_model
from .models import ClientReview, Subscriber

User = get_user_model()

class SignUpForm(UserCreationForm):
    email = forms.EmailField(required=True)

    class Meta:
        model = User
        fields = ("username", "email", "password1", "password2")

class ClientReviewForm(forms.ModelForm):
    class Meta:
        model = ClientReview
        fields = ['text', 'rating', 'position', 'photo','category']
        widgets = {
            'text': forms.Textarea(attrs={'rows':4}),
            'rating': forms.NumberInput(attrs={'min':0, 'max':5, 'step':0.1}),
        }

class SubscribeForm(forms.ModelForm):
    class Meta:
        model = Subscriber
        fields = ['email']