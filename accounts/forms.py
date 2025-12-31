from django import forms
from django.contrib.auth.models import User
from django.contrib.auth.forms import UserCreationForm
from django.core.exceptions import ValidationError


class UserRegistrationForm(UserCreationForm):
      email = forms.EmailField(required=True, widget=forms.EmailInput(attrs={'placeholder': 'you@example.com'}))
      first_name = forms.CharField(widget=forms.TextInput(attrs={'placeholder': 'First Name'}))
      last_name = forms.CharField(widget=forms.TextInput(attrs={'placeholder': 'Last Name'}))
    
      class Meta:
            model = User
            fields = ['username','first_name','last_name','email']


      def clean_email(self):
            email = self.cleaned_data.get('email')
            if User.objects.filter(email=email).exists():
                raise ValidationError("Email already exists")
            return email



class ChangeUserForm(forms.ModelForm):
      class Meta:
            model = User
            fields = ['username','first_name','last_name','email']
            

    # password = forms.CharField(widget=forms.PasswordInput)
    # confirm_password = forms.CharField(widget=forms.PasswordInput)

    # class Meta:
    #     model = User
    #     fields = ['username', 'email', 'password']

    # def clean(self):
    #     cleaned_data = super().clean()
    #     password = cleaned_data.get("password")
    #     confirm_password = cleaned_data.get("confirm_password")

    #     if password != confirm_password:
    #         raise forms.ValidationError("Passwords do not match")           