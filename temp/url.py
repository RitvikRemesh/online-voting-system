from django.conf.urls import url
from temp import views

urlpatterns=[
    url('admin/',views.admin),
    url('home/',views.home),
    url('student/',views.student),
    url('main/',views.main_home),
    url('ms/',views.main_student),
    url('am/',views.main_admin)
]