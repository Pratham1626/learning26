from django.urls import path
from . import views

urlpatterns = [
    path("dashboard/", views.studentDashboard, name="dashboard"),
    path("rollno/", views.studentRollNo, name="rollno"),
    path("mark/", views.studentmark, name="mark"),
]
