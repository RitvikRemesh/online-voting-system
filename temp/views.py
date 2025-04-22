from django.shortcuts import render

# Create your views here.
def admin(request):
    return render(request,'temp/admin.html')

def home(request):
    return render(request,'temp/home.html')

def student(request):
    return render(request,'temp/student.html')

def main_home(request):
    return render(request,'temp/main home.html')

def main_student(request):
    return render(request,'temp/main student.html')

def main_admin(request):
    return render(request,'temp/main admin.html')