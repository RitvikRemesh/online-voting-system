from django.conf.urls import url
from student import views

urlpatterns = [
    url('mng_candidate/', views.manage_candidate),
    url('mng student/',views.manage_student),
    url('student/', views.post_student),
    url('stviewwww/', views.view_student),
    url('stdeww/',views.vview_student),
    url('update/(?P<idd>\w+)',views.update)


]