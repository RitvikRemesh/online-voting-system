from apps.login.access import admin_only
from django.urls import path
from apps.student import views

urlpatterns = [
    path('mng_candidate/', admin_only(views.manage_candidate)),
    path('mng student/',admin_only(views.manage_student)),
    path('student/', admin_only(views.post_student)),
    path('stviewwww/', admin_only(views.view_student)),
    path('stdeww/',admin_only(views.vview_student)),
    path('update/<int:idd>',admin_only(views.update))


]
