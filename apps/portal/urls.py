from apps.login.access import admin_only, student_only
from django.urls import path
from apps.portal import views

urlpatterns=[
    path('admin/',admin_only(views.admin)),
    path('home/',views.home),
    path('student/',student_only(views.student)),
    path('main/',views.main_home),
    path('ms/',student_only(views.main_student)),
    path('am/',admin_only(views.main_admin))
]
