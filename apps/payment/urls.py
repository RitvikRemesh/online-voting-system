from apps.login.access import admin_only, student_only
from django.urls import path
from apps.payment import views

urlpatterns = [
    path('payment/', student_only(views.post_payment)),
    path('payment_view/', admin_only(views.view_payment)),


]
