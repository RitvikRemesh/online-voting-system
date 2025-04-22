from django.http import HttpResponseRedirect, HttpResponse
from django.shortcuts import render
from request_voting.models import Request
from result.models import Result
from vote.models import Vote
import datetime as dtm

def post_request(request):
    ss=request.session["u_id"]
    context={
        'msg':''
    }
    if request.method=='POST':
        olist=Request.objects.filter(student_id=ss)
        if len(olist)>0:
            context = {
                'msg': 'Already Submit Application'
            }
        else:
            obj=Request()
            obj.student_id=ss
            obj.status='pending'
            obj.date_of_submission=dtm.datetime.today()
            obj.time_of_submission=dtm.datetime.now()
            obj.position=request.POST.get('position')
            obj.save()
            idd=obj.request_id

            return HttpResponseRedirect('/request_voting/pay/'+str(idd))
    return render(request,'request_voting/request.html',context)

def view_request_status(request):
    ss=request.session["u_id"]
    obb = Request.objects.filter(student_id=ss)
    context = {
        's': obb
    }
    return render(request,'request_voting/view request status.html',context)

def vw(request):
    obb = Request.objects.filter(status="Approved")
    context = {
        's': obb
    }
    return render(request,'request_voting/vwcndi.html',context)

def uu(request):
    obb = Request.objects.filter(status="Approved")
    context = {
        's': obb
    }
    return render(request,'request_voting/vwcndistu.html',context)

def manage_req(request):
    obb = Request.objects.all()
    context = {
        's': obb
    }
    return render(request,'request_voting/mng request.html',context)

from schedule.models import Schedule
from datetime import datetime
from student.models import Student
def vpos(request):
    now=datetime.now()
    dt=now.strftime('%Y-%m-%d')
    tm=now.strftime('%H:%M:%S')
    time_format = "%H:%M:%S"
    objs=Schedule.objects.filter(date=dt)
    vosch=0
    if len(objs)>0:
        for o in objs:
            sttime=datetime.strptime(str(o.starting_time),time_format)
            entime=datetime.strptime(str(o.ending_time),time_format)
            cutime= datetime.strptime(tm, time_format)
            print(sttime)
            print(entime)
            print(cutime)
            if cutime>=sttime and cutime<=entime:
                vosch=o.schedule_id
                break
            else:
                vosch=0
        print('ddddd',vosch)
        if vosch==0:
            return HttpResponse('Polling not started')
        else:
            print(dt)
            print(tm)

            obb = Request.objects.all()

            print(request.session['u_id'])
            stobj=Student.objects.get(student_id=request.session['vu_id'])
            context = {
                's': obb,
                'st': stobj.departmentl
            }
            return render(request,'request_voting/position.html',context)
    else:
        return HttpResponse('Polling not started')
    # return render(request, 'request_voting/position.html')

def vcand(request,idd):
    # pos=['CS rep','commerece rep','MCJ','economics rep','management rep','english rep','finearts','join secretary','general caption','magazine editor','UUC','general secretary','vice chairman','chairman']
    pos = ['Computer science rep', 'commerece rep', 'MCJ', 'economics rep', 'management rep', 'english rep','first year ug rep','second year ug rep','third year ug rep','first year pg rep','second year pg rep','finearts','join secretary', 'general caption', 'magazine editor', 'UUC', 'general secretary', 'vice chairman','chairman']
    request.session["post"] =idd
    ss=request.session["u_id"]
    # print([int(idd)])
    # obj = Vote.objects.filter(position=pos[int(idd)], student_id=ss)
    obj = Vote.objects.filter(vpost=pos[int(idd)], student_id=ss)
    print(pos[int(idd)])
    if len(obj) > 0:
        return HttpResponse("Already votted this position")
    else:
        obb = Request.objects.filter(position=pos[int(idd)],status="Approved",payment_status="Paid")
        context = {
            's': obb
        }
        return render(request, 'request_voting/candidate_view.html', context)
    return render(request,'request_voting/candidate_view.html',context)

def approve(request,idd):
    obj=Request.objects.get(request_id=idd)
    obj.status='Approved'
    obj.save()


    obb=Result.objects.filter(vote_id=obj.student_id)
    if len(obb)>0:
        ob=obb[0]
    else:
        ob=Result()
    ob.request_id=obj.request_id
    ob.vote_id=obj.student_id
    ob.result=0
    ob.save()
    
    return manage_req(request)

def reject(request,idd):
    obj=Request.objects.get(request_id=idd)
    obj.status="Rejected"
    obj.save()
    return manage_req(request)



def post_payment(request,idd):
    if request.method=="POST":
        obb = Request.objects.get(request_id=idd)
        obb.payment_status = "Paid"
        obb.save()
        return HttpResponseRedirect('/payrazor/payment-form')
    return render(request,'request_voting/payment_status.html')










