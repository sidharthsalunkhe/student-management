
from django.db import models
from django.contrib.auth.models import User
from django.contrib.auth.models import AbstractUser

class StudentData(models.Model):
    enrollID = models.CharField(max_length=10, unique=True)
    Fname = models.CharField(max_length=100)
    Lname = models.CharField(max_length=100)
    email = models.EmailField(max_length=100, unique=True)
    date_of_birth = models.DateField()
    department_menu  = [
        ('Mechanical','Mechanical'),
        ('Computer Science','Computer Science'),
        ('Civil','Civil'),
        ('Machine Learning','Machine Learning'),
        ('Statistics','Statistics'),
    ]
    department = models.CharField(max_length=30,choices=department_menu, blank=False, null=False)

    def __str__(self):
        return self.Fname

class Teacher(models.Model):
    user = models.ForeignKey(User, on_delete=models.CASCADE)
    email = models.EmailField(max_length=100)

    def __str__(self):
        return self.teacherName

