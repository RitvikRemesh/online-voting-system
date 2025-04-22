# payment/urls.py
from django.urls import path
from .views import payment_form

urlpatterns = [
    path('payment-form/', payment_form, name='payment_form'),
]
