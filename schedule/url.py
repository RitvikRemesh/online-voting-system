from django.conf.urls import url
from schedule import views

urlpatterns = [
    url('schedule/', views.post_schedule),
    url('view/',views.view_schedule),




]