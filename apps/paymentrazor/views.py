import base64
import hashlib
import hmac
import json
import os
import re
from urllib.request import Request as APIRequest, urlopen

from django.db import transaction
from django.http import HttpResponse, HttpResponseBadRequest
from django.shortcuts import get_object_or_404, redirect, render

from apps.payment.models import Payment
from apps.request_voting.models import Request

FEE_PAISE = 50000


def gateway(path, data=None):
    credentials = os.environ["RAZORPAY_KEY_ID"] + ":" + os.environ["RAZORPAY_KEY_SECRET"]
    headers = {
        "Authorization": "Basic " + base64.b64encode(credentials.encode()).decode(),
        "Content-Type": "application/json",
    }
    body = json.dumps(data).encode() if data else None
    with urlopen(APIRequest("https://api.razorpay.com/v1/" + path, body, headers), timeout=10) as response:
        return json.load(response)


def payment_form(request):
    application = get_object_or_404(
        Request, pk=request.session.get("application"), student=request.student, status="pending"
    )
    if application.payment_status == "Paid":
        return redirect("/request_voting/view/")
    try:
        key = os.environ["RAZORPAY_KEY_ID"]
        secret = os.environ["RAZORPAY_KEY_SECRET"]
        if not key or not secret:
            raise ValueError
        if request.method == "POST":
            return verify(request, application, secret)
        if not application.order_id:
            order = gateway("orders", {"amount": FEE_PAISE, "currency": "INR"})
            Request.objects.filter(pk=application.pk, order_id=None).update(order_id=order["id"])
            application.refresh_from_db()
        return render(request, "paymentrazor.html", {"key": key, "order": application.order_id})
    except (KeyError, ValueError, OSError, TypeError):
        return HttpResponse("Payment service unavailable. Check your status before retrying.", status=503)


def verify(request, application, secret):
    payment_id = request.POST.get("payment_id", "")
    signature = request.POST.get("signature", "")
    if not application.order_id or not re.fullmatch(r"pay_[a-zA-Z0-9]+", payment_id):
        return HttpResponseBadRequest("Invalid payment.")
    message = f"{application.order_id}|{payment_id}".encode()
    expected = hmac.new(secret.encode(), message, hashlib.sha256).hexdigest()
    if not hmac.compare_digest(expected.encode(), signature.encode()):
        return HttpResponseBadRequest("Invalid signature.")
    receipt = gateway("payments/" + payment_id)
    if (receipt["order_id"] != application.order_id or receipt["id"] != payment_id
            or receipt["amount"] != FEE_PAISE or receipt["currency"] != "INR"
            or receipt["status"] != "captured"):
        return HttpResponseBadRequest("Payment unconfirmed. Contact the administrator before retrying.")
    with transaction.atomic():
        changed = Request.objects.filter(pk=application.pk, status="pending").exclude(
            payment_status="Paid"
        ).update(payment_status="Paid")
        if changed:
            Payment.objects.create(student=request.student, amount=FEE_PAISE // 100, status="Paid")
    return redirect("/request_voting/view/")
