from django.shortcuts import render
from payment.models import Payment
from django.http import HttpResponseRedirect
# Create your views here.
def post_payment(request):
    ss=request.session["u_id"]
    if request.method=='POST':
        obj=Payment()
        obj.student_id=ss
        obj.amount=request.POST.get('txt')
        obj.status='pending'
        obj.save()

    return render(request,'payment/payment.html')

def view_payment(request):
    obb = Payment.objects.all()
    context = {
        's': obb
    }
    return render(request,'payment/view payment.html',context)
