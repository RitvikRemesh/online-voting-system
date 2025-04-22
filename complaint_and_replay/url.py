from django.conf.urls import url
from complaint_and_replay import views


urlpatterns=[
    url('complaint/',views.post_complaint),
    url('reply/(?P<idd>\w+)',views.post_replay),
    url('view/',views.view_complaint),
    url('viewreplay/',views.view_replay),

]