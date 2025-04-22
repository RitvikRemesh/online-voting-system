from django.shortcuts import render
from feedback.models import Feedback
import datetime

# Create your views here.
def post_feedback(request):
    ss=request.session["u_id"]
    if request.method=='POST':
        obj=Feedback()
        obj.feedback=request.POST.get('name')
        obj.student_id=ss
        obj.date=datetime.datetime.today()
        obj.time=datetime.datetime.today()
        obj.save()
    return render(request, 'feedback/feedback.html')



def view_feedback(request):
    obb = Feedback.objects.all()
    context = {
        's': obb
    }
    return render(request,'feedback/view feedback.html',context)


