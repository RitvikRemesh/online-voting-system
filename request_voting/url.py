from django.urls import path
from request_voting import views

urlpatterns = [
    path('mng request/', views.manage_req),
    path('request/', views.post_request),
    path('view/',views.view_request_status),
    path('approve/<int:idd>',views.approve),
    path('reject/<int:idd>',views.reject),
    path('pay/<int:idd>',views.post_payment),
    path('position/',views.vpos),
    path('cdv/<int:idd>',views.vcand),

    path('aa/',views.vw),
    path('uu/',views.uu),



]
