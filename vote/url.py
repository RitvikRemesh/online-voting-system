from login.access import admin_only, student_only
from django.urls import path
from vote import views

urlpatterns = [
    # path('view voting result/', student_only(views.view_vote)),
    path('vote/<int:idd>', student_only(views.post_vote)),
    path('cat/',admin_only(views.view_category_percentage)),
    path('stdview/', student_only(views.stud_view))
    # path('pie/',student_only(views.pie_chart))

]
