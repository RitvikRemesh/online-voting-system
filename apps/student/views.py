from django import forms
from django.contrib.auth.hashers import make_password
from django.contrib.auth.password_validation import validate_password
from django.db import transaction
from django.http import HttpResponseBadRequest
from django.shortcuts import get_object_or_404, redirect, render
from apps.login.models import Login
from .models import Student


class StudentForm(forms.Form):
    txt = forms.CharField(max_length=45)
    dte = forms.DateField()
    phone = forms.RegexField(r"^[0-9]{10}$")
    gender = forms.ChoiceField(choices=[(v, v) for v in ("male", "female", "others")])
    dept = forms.CharField(max_length=45)
    year = forms.CharField(max_length=45)
    password = forms.CharField(required=False, validators=[validate_password], strip=False)


StudentForm.base_fields["class"] = forms.CharField(max_length=45)


@transaction.atomic
def save_student(request, student):
    form = StudentForm(request.POST)
    if not form.is_valid() or "Select" in form.cleaned_data.values():
        return HttpResponseBadRequest("Check all fields and use a strong password of 8+ characters.")
    data = form.cleaned_data
    account = Login(type="student")
    if student.pk:
        account = get_object_or_404(Login, type="student", u_id=student.pk)
    elif not data["password"]:
        return HttpResponseBadRequest("An initial password is required.")
    if Login.objects.filter(username=data["phone"]).exclude(pk=account.pk).exists():
        return HttpResponseBadRequest("Phone number already registered.")
    student.name = data["txt"]
    student.dob = data["dte"].isoformat()
    student.phone_no = data["phone"]
    student.gender = data["gender"]
    student.departmentl = data["dept"]
    student.class_field = data["class"]
    student.year = data["year"]
    student.save()
    account.username = student.phone_no
    account.u_id = student.pk
    if data["password"]:
        account.password = make_password(data["password"])
    account.save()
    return redirect("/temp/admin/")


def post_student(request):
    if request.method == "POST":
        return save_student(request, Student(status="pending"))
    return render(request, "student/student.html")


def update(request, idd):
    student = get_object_or_404(Student, pk=idd)
    if request.method == "POST":
        return save_student(request, student)
    return render(request, "student/update.html", {"s": student})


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
