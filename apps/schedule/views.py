from django import forms
from django.http import HttpResponseBadRequest
from django.shortcuts import redirect, render
from django.utils import timezone

from .models import Schedule


def polls_open():
    now = timezone.localtime()
    return Schedule.objects.filter(
        date=now.date(), starting_time__lte=now.time(), ending_time__gt=now.time()
    ).exists()


class ScheduleForm(forms.Form):
    dte = forms.DateField()
    time = forms.TimeField()
    etime = forms.TimeField()


def post_schedule(request):
    if request.method == "POST":
        form = ScheduleForm(request.POST)
        if not form.is_valid():
            return HttpResponseBadRequest("Enter a valid date and times.")
        data = form.cleaned_data
        if data["time"] >= data["etime"]:
            return HttpResponseBadRequest("End time must be after start time.")
        Schedule.objects.get_or_create(
            date=data["dte"], starting_time=data["time"], ending_time=data["etime"]
        )
        return redirect("/temp/admin/")
    return render(request, "schedule/schedule.html")


def view_schedule(request):
    return render(request, "schedule/view_schedule.html", {"s": Schedule.objects.order_by("date", "starting_time")})
