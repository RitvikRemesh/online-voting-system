from django.conf.urls import url
from request_voting import views

urlpatterns = [
    url('mng request/', views.manage_req),
    url('request/', views.post_request),
    url('view/',views.view_request_status),
    url('approve/(?P<idd>\w+)',views.approve),
    url('reject/(?P<idd>\w+)',views.reject),
    url('pay/(?P<idd>\w+)',views.post_payment),
    url('position/',views.vpos),
    url('cdv/(?P<idd>\w+)',views.vcand),

    url('aa/',views.vw),
    url('uu/',views.uu),



]