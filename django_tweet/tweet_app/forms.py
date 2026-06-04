from django import forms
from django.contrib.auth.forms import AuthenticationForm, UserCreationForm
from django.contrib.auth.models import User
from .models import UserProfile


class addtweetform(forms.Form):
    nickname_input = forms.CharField(label="Nickname", max_length=50)
    message_input  = forms.CharField(label="Message",  max_length=100)


class MyLoginForm(AuthenticationForm):
    username = forms.CharField(
        widget=forms.TextInput(attrs={
            "class": "form-control-custom",
            "placeholder": "Kullanıcı adı"
        })
    )
    password = forms.CharField(
        widget=forms.PasswordInput(attrs={
            "class": "form-control-custom",
            "placeholder": "Şifre"
        })
    )


class signupform(UserCreationForm):
    username = forms.CharField(
        label="Kullanıcı Adı",
        widget=forms.TextInput(attrs={
            "class": "form-control-custom",
            "placeholder": "Kullanıcı adın"
        })
    )
    password1 = forms.CharField(
        label="Şifre",
        widget=forms.PasswordInput(attrs={
            "class": "form-control-custom",
            "placeholder": "Şifreni gir"
        })
    )
    password2 = forms.CharField(
        label="Şifre Tekrar",
        widget=forms.PasswordInput(attrs={
            "class": "form-control-custom",
            "placeholder": "Şifreni tekrar gir"
        })
    )

    class Meta:
        model  = User
        fields = ["username", "password1", "password2"]


class ProfileUpdateForm(forms.ModelForm):
    class Meta:
        model   = UserProfile
        fields  = ['profil_image']
        widgets = {
            'profil_image': forms.FileInput(attrs={
                'class': 'custom-file-input-pp'
            })
        }
