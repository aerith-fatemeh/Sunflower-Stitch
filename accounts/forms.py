from django import forms
from django.contrib.auth.forms import UserCreationForm, PasswordChangeForm 
from .models import User
from .models import TailorApplication

class RegisterForm(UserCreationForm):

    class Meta:
        model = User
        fields = [
            'username',
            'first_name',
            'last_name',
            'email',
            'phone',
        ]

        labels = {
            'username': 'نام کاربری',
            'first_name': 'نام',
            'last_name': 'نام خانوادگی',
            'email': 'ایمیل',
            'phone': 'شماره تلفن',
        }

    def save(self, commit=True):
        user = super().save(commit=False)
        user.role = 'customer'

        if commit:
            user.save()

        return user

class TailorApplicationForm(forms.ModelForm):

    class Meta:
        model = TailorApplication
        fields = [
            'shop_name',
            'address',
            'experience',
            'description',
        ]

        labels = {
            'shop_name': 'نام مزون',
            'address': 'آدرس',
            'experience': 'سابقه کاری (سال)',
            'description': 'توضیحات',
        }

class UserUpdateForm(forms.ModelForm):

    class Meta:
        model = User
        fields = [
            'first_name',
            'last_name',
            'email',
            'phone',
        ]

        labels = {
            'first_name': 'نام',
            'last_name': 'نام خانوادگی',
            'email': 'ایمیل',
            'phone': 'شماره تماس',
        }