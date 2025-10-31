from django.contrib import admin
from .models import StudentData, Teacher
from django.contrib.auth.models import User
from django.contrib.auth.models import AbstractUser

admin.site.register(StudentData)
admin.site.register(Teacher)
# admin.site.register(AbstractUser)
