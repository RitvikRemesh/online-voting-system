from django.conf.urls import url
from vote import views

urlpatterns = [
    # url('view voting result/', views.view_vote),
    url('vote/(?P<idd>\w+)', views.post_vote),
    url('cat/',views.view_category_percentage),
    url('stdview/', views.stud_view)
    # url('pie/',views.pie_chart)

]