from functools import wraps
from secrets import compare_digest

from django.http import HttpResponseForbidden
from django.shortcuts import redirect
from django.views.decorators.cache import never_cache

from apps.student.models import Student
from .models import Login


def require_role(role):
    def protect(view):
        @wraps(view)
        @never_cache
        def checked(request, *args, **kwargs):
            session = request.session
            if not session.get("account"):
                return redirect("/login/login/")
            if session.get("role") != role:
                return HttpResponseForbidden("Access denied.")
            account = Login.objects.filter(
                pk=session["account"], type=role, u_id=session.get("u_id")
            ).first()
            if account and not compare_digest(session.get("auth_hash", ""), account.session_hash()):
                account = None
            if account and role == "student":
                request.student = Student.objects.filter(
                    pk=account.u_id, phone_no=account.username
                ).first()
                if not request.student:
                    account = None
            if not account:
                session.flush()
                return redirect("/login/login/")
            return view(request, *args, **kwargs)
        return checked
    return protect


admin_only = require_role("admin")
student_only = require_role("student")
