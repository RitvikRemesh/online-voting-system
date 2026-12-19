from apps.login.access import admin_only, student_only
from django.urls import path
from apps.vote import views

urlpatterns = [
    # path('view voting result/', student_only(views.view_vote)),
    path('vote/<int:idd>', student_only(views.post_vote)),
    path('cat/',admin_only(views.results)),
    path('stdview/', student_only(views.results))
    # path('pie/',student_only(views.pie_chart))

]
