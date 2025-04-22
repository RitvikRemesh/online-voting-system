from django.conf.urls import url
from login import views

urlpatterns = [
    url('login/', views.login),
    url('otp/',views.generate)

]