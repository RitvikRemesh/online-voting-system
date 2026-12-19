from django.shortcuts import render
from apps.payment.models import Payment
from django.http import HttpResponseRedirect
# Create your views here.
def post_payment(request):
    return HttpResponseRedirect("/request_voting/view/")


def view_payment(request):
    obb = Payment.objects.all()
    context = {
        's': obb
    }
    return render(request,'payment/view payment.html',context)
