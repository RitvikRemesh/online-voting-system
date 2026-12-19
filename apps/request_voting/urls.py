from apps.login.access import admin_only, student_only
from django.urls import path
from apps.request_voting import views

urlpatterns = [
    path('mng request/', admin_only(views.manage_req)),
    path('request/', student_only(views.post_request)),
    path('view/',student_only(views.view_request_status)),
    path('approve/<int:idd>',admin_only(views.approve)),
    path('reject/<int:idd>',admin_only(views.reject)),
    path('pay/<int:idd>',student_only(views.post_payment)),
    path('position/',student_only(views.vpos)),
    path('cdv/<int:idd>',student_only(views.vcand)),

    path('aa/',admin_only(views.vw)),
    path('uu/',student_only(views.uu)),



]
