from apps.login.access import admin_only, student_only
from django.urls import path
from apps.feedback import views


urlpatterns=[
    path('feedback/', student_only(views.post_feedback)),
    path('view/',admin_only(views.view_feedback)),


]
