from django.http import HttpResponseBadRequest
from django.shortcuts import get_object_or_404, redirect, render
from django.utils import timezone
from apps.complaint_and_replay.models import ComplaintAndReply




def post_complaint(request):
    ss=request.session["u_id"]
    if request.method=='POST':
        obj=ComplaintAndReply()
        obj.complaint = request.POST.get("name", "").strip()
        if not 1 <= len(obj.complaint) <= 45:
            return HttpResponseBadRequest("Enter 1 to 45 characters.")
        now = timezone.localtime()
        obj.date = now.date()
        obj.reply='pending'
        obj.student_id=ss
        obj.time = now.time()
        obj.save()
        return redirect("/temp/student/")
    return render(request, 'complaint_and_replay/complaint.html')

def post_replay(request,idd):
    if request.method=='POST':
        obj = get_object_or_404(ComplaintAndReply, pk=idd)
        obj.reply = request.POST.get("name", "").strip()
        if not 1 <= len(obj.reply) <= 45:
            return HttpResponseBadRequest("Enter 1 to 45 characters.")
        obj.save()
        return redirect("/complaint_and_replay/view/")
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
