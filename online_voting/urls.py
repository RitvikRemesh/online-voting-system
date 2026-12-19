"""online_voting URL Configuration

The `urlpatterns` list routes URLs to views. For more information please see:
    https://docs.djangoproject.com/en/3.2/topics/http/urls/
Examples:
Function views
    1. Add an import:  from my_app import views
    2. Add a URL to urlpatterns:  path('', views.home, name='home')
Class-based views
    1. Add an import:  from other_app.views import Home
    2. Add a URL to urlpatterns:  path('', Home.as_view(), name='home')
Including another URLconf
    1. Import the include() function: from django.urls import include, path
    2. Add a URL to urlpatterns:  path('blog/', include('blog.urls'))
"""
from django.contrib import admin
from django.urls import path
from django.urls import include
from apps.portal import views
urlpatterns = [
    path('admin/', admin.site.urls),
    path('complaint_and_replay/', include('apps.complaint_and_replay.urls')),
    path('feedback/',include('apps.feedback.urls')),
    path('login/',include('apps.login.urls')),
    path('payment/',include('apps.payment.urls')),
    path('request_voting/',include('apps.request_voting.urls')),
    path('result/',include('apps.result.urls')),
    path('rules/',include('apps.rules.urls')),
    path('schedule/',include('apps.schedule.urls')),
    path('student/',include('apps.student.urls')),
    path('vote/',include('apps.vote.urls')),
    path('voting_percentage/',include('apps.voting_percentage.urls')),
    path('temp/',include('apps.portal.urls')),
    path('payrazor/',include('apps.paymentrazor.urls')),
    path('',views.home),

]
