from apps.login.access import student_only
# payment/urls.py
from django.urls import path
from .views import payment_form

urlpatterns = [
    path('payment-form/', student_only(payment_form), name='payment_form'),
]
