from django.urls import path
from complaint_and_replay import views


urlpatterns=[
    path('complaint/',views.post_complaint),
    path('reply/<int:idd>',views.post_replay),
    path('view/',views.view_complaint),
    path('viewreplay/',views.view_replay),

]
