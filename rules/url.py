from django.urls import path
from rules import views

urlpatterns = [
    path('rules/', views.post_rules),
    path('rule_view/',views.view_rules)


]
