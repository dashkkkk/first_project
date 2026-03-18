from django.urls import path
from . import views

urlpatterns = [
    path('', views.home, name='home'),
    path('program/', views.program, name='program'),
    path('classmates/', views.classmates, name='classmates'),
    path('task/', views.task, name='task'),
]