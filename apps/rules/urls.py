from apps.login.access import admin_only, student_only
from django.urls import path
from apps.rules import views

urlpatterns = [
    path('rules/', admin_only(views.post_rules)),
    path('rule_view/',student_only(views.view_rules))


]
