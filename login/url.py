from django.urls import path
from login import views

urlpatterns = [
    path('logout/', views.logout),
    path('login/', views.login),
    path('otp/',views.generate)

]
