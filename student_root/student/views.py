
from django.shortcuts import render, redirect, get_object_or_404
from .models import StudentData
from .forms import AddStudentForm, FacultyRegistration
from django.contrib.auth import login
from django.contrib.auth.decorators import login_required
from django.contrib.auth.models import User


def home(request):
    students = StudentData.objects.all()
    return render(request, "all_list.html", {"students": students})

#create
@login_required
def Add_Student(request):
    if(request.method == 'POST'):
        form = AddStudentForm(request.POST)
        if(form.is_valid()):
            student = form.save(commit=False)
            student.user = request.user
            form.save()
            return redirect("home")
    else:
        form = AddStudentForm()
    return render(request, "add_update_student.html", {"form":form})

#update
@login_required
def Update_Student(request, student_id):
    student = get_object_or_404(StudentData, pk=student_id)
    if(request.method == 'POST'):
        form = AddStudentForm(request.POST, instance=student)
        if(form.is_valid()):
            student = form.save(commit=False)
            student.user = request.user
            form.save()
            return redirect("home")
    else:
        form = AddStudentForm(instance=student)
    return render(request, "add_update_student.html", {"form":form})

#Delete
@login_required
def Delete_Student(request, student_id):
    student = get_object_or_404(StudentData, pk=student_id)
    if(request.method == 'POST'):
        student.delete()
        return redirect("home")
    return render(request, "confirm_delete.html", {"student": student})

#Register
def Register_Faculty(request):
    if(request.method == 'POST'):
        form = FacultyRegistration(request.POST)
        if(form.is_valid()):
            faculty = form.save(commit=False)
            faculty.set_password(form.cleaned_data['password1'])
            form.save()
            login(request, faculty)
            return redirect("create")
    else:
        form = FacultyRegistration()
    return render(request, "registration/register.html", {"form": form})