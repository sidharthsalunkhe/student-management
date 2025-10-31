
from django.urls import path
from . import views

urlpatterns = [
    path('', views.home, name="home"),
    path('create/', views.Add_Student, name="create"),
    path('edit/<int:student_id>/', views.Update_Student, name="edit"),
    path('delete/<int:student_id>/', views.Delete_Student, name="delete"),
    path('register/', views.Register_Faculty, name="register"),
]