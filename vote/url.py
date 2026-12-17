from django.urls import path
from vote import views

urlpatterns = [
    # path('view voting result/', views.view_vote),
    path('vote/<int:idd>', views.post_vote),
    path('cat/',views.view_category_percentage),
    path('stdview/', views.stud_view)
    # path('pie/',views.pie_chart)

]
