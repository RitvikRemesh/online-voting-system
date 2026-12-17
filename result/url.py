from login.access import admin_only, student_only
from django.urls import path
from result import views

urlpatterns = [
    path('results/',admin_only(views.post_result)),
    path('view/',student_only(views.view_result)),





]
