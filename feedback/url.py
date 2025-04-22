from django.conf.urls import url
from feedback import views


urlpatterns=[
    url('feedback/', views.post_feedback),
    url('view/',views.view_feedback),


]