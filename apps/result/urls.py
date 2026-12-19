from apps.login.access import admin_only, student_only
from django.urls import path
from apps.vote import views

urlpatterns = [
    path('results/',admin_only(views.results)),
    path('view/',student_only(views.results)),





]
