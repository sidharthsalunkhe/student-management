
from django import forms
from .models import StudentData, Teacher
from datetime import date
from django.contrib.auth.forms import UserCreationForm
from django.contrib.auth.models import User


class AddStudentForm(forms.ModelForm):
    class Meta:
        model = StudentData
        fields = '__all__'
        widgets = {
            'date_of_birth': forms.DateInput(attrs={'type':'date'})
        }

    def clean_date_of_birth(self):
        dob = self.cleaned_data['date_of_birth']
        if(dob > date.today()):
            raise forms.ValidationError("Date of birth cannot be in the future.")
        return dob

class FacultyRegistration(UserCreationForm):
    email = forms.EmailField(max_length=100)
    class Meta:
        model = User 
        fields = ['username', 'email', 'password1', 'password2']

