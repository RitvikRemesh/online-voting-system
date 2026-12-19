from django.http import HttpResponseBadRequest
from django.shortcuts import redirect, render
from django.utils import timezone
from apps.feedback.models import Feedback


def post_feedback(request):
    ss=request.session["u_id"]
    if request.method=='POST':
        obj=Feedback()
        obj.feedback = request.POST.get("name", "").strip()
        if not 1 <= len(obj.feedback) <= 45:
            return HttpResponseBadRequest("Enter 1 to 45 characters.")
        obj.student_id=ss
        now = timezone.localtime()
        obj.date = now.date()
        obj.time = now.time()
        obj.save()
        return redirect("/temp/student/")
    return render(request, 'feedback/feedback.html')



def view_feedback(request):
    obb = Feedback.objects.all()
    context = {
        's': obb
    }
    return render(request,'feedback/view feedback.html',context)
