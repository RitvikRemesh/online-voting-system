from apps.login.access import admin_only, student_only
from django.urls import path
from apps.complaint_and_replay import views


urlpatterns=[
    path('complaint/',student_only(views.post_complaint)),
    path('reply/<int:idd>',admin_only(views.post_replay)),
    path('view/',admin_only(views.view_complaint)),
    path('viewreplay/',student_only(views.view_replay)),

]
