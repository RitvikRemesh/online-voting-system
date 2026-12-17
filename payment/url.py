from django.urls import path
from payment import views

urlpatterns = [
    path('payment/', views.post_payment),
    path('payment_view/', views.view_payment),


]
