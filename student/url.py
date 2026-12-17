from django.urls import path
from student import views

urlpatterns = [
    path('mng_candidate/', views.manage_candidate),
    path('mng student/',views.manage_student),
    path('student/', views.post_student),
    path('stviewwww/', views.view_student),
    path('stdeww/',views.vview_student),
    path('update/<int:idd>',views.update)


]
