from django.urls import path
from result import views

urlpatterns = [
    path('results/',views.post_result),
    path('view/',views.view_result),





]
