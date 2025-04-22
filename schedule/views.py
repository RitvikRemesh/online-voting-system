from django.shortcuts import render
from schedule.models import  Schedule

# Create your views here.
def post_schedule(request):
    if request.method == 'POST':
        obj=Schedule()
        obj.starting_time=request.POST.get('time')
        obj.ending_time=request.POST.get('etime')
        obj.date=request.POST.get('dte')
        obj.save()
    return render(request,'schedule/schedule.html')

def view_schedule(request):
    obb =Schedule.objects.all()
    context = {
        's': obb
    }
    return render(request,'schedule/view_schedule.html',context)
