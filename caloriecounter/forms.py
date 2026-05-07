from django import forms
from caloriecounter.models import *
from  django.contrib.auth.forms import AuthenticationForm,UserCreationForm


class RegisterForm (UserCreationForm):
    class Meta:
        model = User
        fields = ['username','email','password1','password2']

class LoginForm(AuthenticationForm):
    pass


class UserProfileForm(forms.ModelForm):
    class Meta:
        model = UserInfoModel
        fields = '__all__'
        exclude = ['user','bmr']

class CalorieForm(forms.ModelForm):
    class Meta:
        model = ConsumedCalorieModel
        fields = '__all__'
        exclude = ['consumed_by','created_at']