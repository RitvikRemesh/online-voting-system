from django.shortcuts import render
from student.models import Student
from login.models import Login
# Create your views here.
from django.http import HttpResponseRedirect
def manage_candidate(request):
    obb = Student.objects.all()
    context = {
        's': obb
    }
    return render(request,'student/mng candidate.html',context)

def manage_student(request):
    obb = Student.objects.all()
    context = {
        's': obb
    }
    return render(request,'student/mng student.html',context)

def post_student(request):
    if request.method == 'POST':
        obj=Student()
        obj.status="pending"
        obj.departmentl=request.POST.get("dept")
        obj.name=request.POST.get("txt")
        obj.dob=request.POST.get("dte")
        obj.phone_no=request.POST.get("phone")
        obj.gender=request.POST.get("gender")
        obj.year=request.POST.get("year")
        obj.class_field=request.POST.get("class")
        obj.save()

        obb=Login()
        obb.username=obj.phone_no
        obb.password=obj.dob
        obb.type="student"
        obb.u_id=obj.student_id
        obb.save()
        return HttpResponseRedirect('/temp/admin/')
    return render(request,'student/student.html')

def view_student(request):
    obb = Student.objects.all()
    context = {
        's': obb
    }
    return render(request,'student/view student.html',context)

def vview_student(request):
    obb = Student.objects.all()
    context = {
        's': obb
    }
    return render(request,'student/vview student.html',context)


def update(request,idd):
    obb = Student.objects.get(student_id=idd)
    context = {
        's': obb
    }
    if request.method == 'POST':
        obj=Student.objects.get(student_id=idd)
        obj.departmentl=request.POST.get("dept")
        obj.name=request.POST.get("txt")
        obj.dob=request.POST.get("dte")
        obj.phone_no=request.POST.get("phone")
        obj.year=request.POST.get("year")
        obj.class_field=request.POST.get("class")
        obj.save()
        return manage_student(request)
    return render(request,'student/update.html',context)


