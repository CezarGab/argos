from typing import Any
from django.contrib.auth.forms import AuthenticationForm, UsernameField
from django.core.exceptions import ValidationError
from django.utils.translation import gettext_lazy as _

from django import forms


class UserLoginForm(AuthenticationForm):
    error_css_class = "error"
    required_css_class = "required"
                
    def __init__(self, *args, **kwargs):
        super(UserLoginForm, self).__init__(*args, **kwargs)
        
        self.fields['username'].widget = forms.TextInput(attrs={
            'class': 'uk-input',
            'id': 'user-login',
            'type': 'text',
            'placeholder': 'Username'
        })
        self.fields['password'].widget = forms.PasswordInput(attrs={
            'class': 'uk-input',
            'id': 'user-password',
            'type': 'password',
            'placeholder': 'Password'
        })

        if 'username' in self.errors:
            self.fields['username'].widget.attrs['class'] += ' uk-form-danger'
        if 'password' in self.errors:
            self.fields['password'].widget.attrs['class'] += ' uk-form-danger'