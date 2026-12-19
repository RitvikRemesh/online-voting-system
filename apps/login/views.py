import json
import os
import secrets
import time
from urllib.parse import urlencode
from urllib.request import Request, urlopen

from django.contrib.auth.hashers import check_password
from django.http import HttpResponse
from django.middleware.csrf import rotate_token
from django.shortcuts import redirect, render
from django.views.decorators.http import require_POST

from apps.student.models import Student
from .models import Login


def send_code(phone, code):
    key = os.getenv("FAST2SMS_KEY")
    if not key:
        return False
    data = urlencode({"message": code, "language": "english", "route": "q", "numbers": phone})
    sms = Request("https://www.fast2sms.com/dev/bulkV2", data.encode(), {"authorization": key})
    try:
        with urlopen(sms, timeout=8) as response:
            return json.load(response).get("return") is True
    except (OSError, ValueError, AttributeError):
        return False


def start_session(request, account):
    request.session.flush()
    rotate_token(request)
    request.session.update({
        "role": account.type, "u_id": account.u_id, "account": account.pk,
        "auth_hash": account.session_hash(),
    })
    return redirect(f"/temp/{account.type}/")


def login(request):
    if request.method != "POST":
        return render(request, "login/login.html")
    request.session.flush()
    account = Login.objects.filter(username=request.POST.get("unm", "")).first()
    if account and check_password(request.POST.get("psw", ""), account.password):
        if account.type == "admin":
            return start_session(request, account)
        if account.type == "student":
            student = Student.objects.filter(pk=account.u_id, phone_no=account.username).first()
            code = str(100000 + secrets.randbelow(900000))
            if student:
                if not send_code(student.phone_no, code):
                    return HttpResponse("SMS unavailable. Contact the administrator.", status=503)
                request.session["challenge"] = [account.pk, student.phone_no, code, time.time() + 300, 5, account.session_hash()]
                return redirect("/login/otp/")
    return render(request, "login/login.html", {"msg": "Invalid login details."})


def generate(request):
    challenge = request.session.get("challenge")
    if not challenge or len(challenge) != 6 or time.time() >= challenge[3]:
        request.session.pop("challenge", None)
        return redirect("/login/login/")
    if request.method == "POST":
        pk, phone, code, expiry, tries, auth_hash = challenge
        entered = request.POST.get("otp", "")
        if secrets.compare_digest(entered.encode(), code.encode()):
            account = Login.objects.filter(pk=pk, type="student", username=phone).first()
            if not account or not secrets.compare_digest(auth_hash, account.session_hash()):
                request.session.flush()
                return redirect("/login/login/")
            if Student.objects.filter(pk=account.u_id, phone_no=phone).exists():
                return start_session(request, account)
        if tries <= 1:
            request.session.flush()
            return redirect("/login/login/")
        request.session["challenge"] = [pk, phone, code, expiry, tries - 1, auth_hash]
    return render(request, "login/otp.html", {"invalid": request.method == "POST"})


@require_POST
def logout(request):
    request.session.flush()
    return redirect("/")
