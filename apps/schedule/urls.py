from apps.login.access import admin_only, student_only
from django.urls import path
from apps.schedule import views

urlpatterns = [
    path('schedule/', admin_only(views.post_schedule)),
    path('view/',student_only(views.view_schedule)),




]
