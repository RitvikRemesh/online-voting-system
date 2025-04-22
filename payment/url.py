from django.conf.urls import url
from payment import views

urlpatterns = [
    url('payment/', views.post_payment),
    url('payment_view/', views.view_payment),


]