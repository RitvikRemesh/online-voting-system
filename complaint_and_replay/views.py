from django.shortcuts import render
from complaint_and_replay.models import ComplaintAndReply
import datetime

# Create your views here.


def post_complaint(request):
    ss=request.session["u_id"]
    if request.method=='POST':
        obj=ComplaintAndReply()
        obj.complaint=request.POST.get('name')
        obj.date=datetime.datetime.today()
        obj.reply='pending'
        obj.student_id=ss
        obj.time=datetime.datetime.now()
        obj.save()
    return render(request, 'complaint_and_replay/complaint.html')

def post_replay(request,idd):
    if request.method=='POST':
        obj = ComplaintAndReply.objects.get(complaint_id=idd)
        obj.reply=request.POST.get('name')
        obj.save()
        return view_complaint(request)
    return render(request, 'complaint_and_replay/replay.html')

def view_complaint(request):
    obb=ComplaintAndReply.objects.all()
    context={
        's':obb
    }
    return render(request, 'complaint_and_replay/view complaint.html',context)

def view_replay(request):
    ss=request.session["u_id"]
    obb=ComplaintAndReply.objects.filter(student_id=ss)
    context={
        's':obb
    }
    return render(request, 'complaint_and_replay/view replay.html',context)
