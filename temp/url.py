from django.urls import path
from temp import views

urlpatterns=[
    path('admin/',views.admin),
    path('home/',views.home),
    path('student/',views.student),
    path('main/',views.main_home),
    path('ms/',views.main_student),
    path('am/',views.main_admin)
]
