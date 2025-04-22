from django.conf.urls import url
from rules import views

urlpatterns = [
    url('rules/', views.post_rules),
    url('rule_view/',views.view_rules)


]