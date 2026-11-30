
from django.urls import path
from . import views

urlpatterns = [
    path('',views.students),
    path('home/', views.home, name='home'),
    path('students/', views.student_list, name='student_list'),
    path('teachers_list/',views.teacher_list),
    path('homes/', views.homes, name='home'),
    path('about/', views.about, name='about'),
]
