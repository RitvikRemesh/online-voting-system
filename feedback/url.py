from django.urls import path
from feedback import views


urlpatterns=[
    path('feedback/', views.post_feedback),
    path('view/',views.view_feedback),


]
