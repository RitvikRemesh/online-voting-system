from django.shortcuts import render

# Create your views here.
# rzp_test_Ey8ivDWGODPlAZ == api
# ttmCr5Cy7mQYI2Eck7W6UD3u == sec


from django.shortcuts import render
from django.conf import settings
import razorpay

def payment_form(request):
    razorpay_key = 'rzp_test_Ey8ivDWGODPlAZ'
    context={
        'razorpay_key': razorpay_key,
        'amt':'50000'
    }
    return render(request, 'paymentrazor.html', context)
