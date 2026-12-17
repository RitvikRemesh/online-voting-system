from django.urls import path
from schedule import views

urlpatterns = [
    path('schedule/', views.post_schedule),
    path('view/',views.view_schedule),




]
