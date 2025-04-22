from django.shortcuts import render
from result.models import Result
from request_voting.models import Request
from vote.models import Vote
# Create your views here.
def post_result(request):
    # obb=Request.objects.all()
    # obb1=Vote.objects.all()
    # context={
    #     's':obb,
    #     'b':obb1
    # }
    # if request.method == 'POST':
    #     obj=Result()
    #     obj.result=request.POST.get('re')
    #
    #     obj.request_id=request.POST.get('request_id')
    #
    #     obj.vote_id=request.POST.get('vt')
    #     obj.save()



    return render(request,'result/viewresults.html')
    # return render(request, 'result/result.html', context)

def view_result(request):
    obb = Result.objects.all()
    context = {
        's': obb
    }
    return render(request,'result/view result.html',context)


