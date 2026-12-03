from django import forms
from django.contrib.auth.models import User
from django.contrib.auth.forms import UserCreationForm
from . models import Profile

class RegisterForm(UserCreationForm):
    email = forms.EmailField(required=True)

    class Meta:
        model = User
        fields = ["username", "email", "password1", "password2"]

class ProfileForm(forms.ModelForm):

    class Meta:
        model = Profile

        fields = [
            'profile_picture',
            'bio'
        ]

        widgets = {
            'bio': forms.Textarea(
                attrs={
                    'rows': 4,
                    'placeholder': 'Tell us something about yourself...'
                }
            )
        }