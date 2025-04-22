import requests
from django.http import HttpResponseRedirect, HttpResponse
from django.shortcuts import render
from login.models import Login
from student.models import Student
import datetime
# Create your views here.
def login(request):
    if request.method == "POST":
        uname = request.POST.get("unm")
        passw = request.POST.get("psw")
        obj = Login.objects.filter(username=uname, password=passw)
        tp = ""
        for ob in obj:
            tp = ob.type
            uid = ob.u_id
            if tp == "admin":
                request.session["u_id"] = uid
                return HttpResponseRedirect('/temp/admin/')
            elif tp == "student":
                request.session["u_id"] = uid
                request.session["vu_id"] = uid
                print(uid,'user')
                rn = random.randint(1001, 9999)
                request.session["otp"]=rn
                import datetime
                dt = datetime.datetime.now()
                dt1 = dt.strftime("%Y-%m-%d %H:%M:%S")
                request.session["tm1"]=dt1
                # print(tm)

                objm=Student.objects.filter(student_id=request.session["u_id"])
                for p in objm:
                    print('otp',rn)
                    url = "https://www.fast2sms.com/dev/bulkV2"

                    payload ="message="+ str(rn)+"&language=english&route=q&numbers=" + p.phone_no
                    headers = {
                        # 'authorization': "HEB71WMQNxGImnqyFJkec8ADdUKVXuZp9zwCR3ioSrT5Pjstv05FnkMwP24yIY9aVTZ0Du8pSjr3XUqN",
                        'Content-Type': "application/x-www-form-urlencoded",
                        'Cache-Control': "no-cache",
                    }

                    response = requests.request("POST", url, data=payload, headers=headers)

                    print(response.text)
                    return HttpResponseRedirect('/login/otp/')

                return HttpResponseRedirect('/login/otp/')

        else:
            objlist = "Username or Password incorrect... Please try again...!"
            context = {
                'msg': objlist,
            }
            return render(request,'login/login.html',context)
    return render(request, 'login/login.html')


import random


def generate(request):

    rn=request.session["otp"]
    if request.method=="POST":
        vv=request.POST.get('otp')
        print('hii')
        print(vv)
        print(rn)
        dt = datetime.datetime.now()
        dt2 = dt.strftime("%Y-%m-%d %H:%M:%S")
        from datetime import datetime as cdate
        date_format = "%Y-%m-%d %H:%M:%S"
        dt1=request.session["tm1"]
        # Convert the string to a datetime object
        dtob1 = cdate.strptime(dt1, date_format)
        dtob2 = cdate.strptime(dt2, date_format)

        datediff = dtob2 - dtob1
        days = datediff.days
        seconds = datediff.seconds
        hours, remainder = divmod(seconds, 3600)

        minutes, seconds = divmod(remainder, 60)
        if minutes>5:
            return HttpResponse('User login timeout')
        else:
            if vv == str(rn):
                print('hii')
                return HttpResponseRedirect('/temp/student/')
    return render(request,'login/otp.html')