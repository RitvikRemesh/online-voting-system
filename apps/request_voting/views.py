from django.http import Http404, HttpResponseBadRequest, HttpResponseForbidden
from django.shortcuts import get_object_or_404, redirect, render
from django.utils import timezone
from django.views.decorators.http import require_POST

from apps.schedule.views import polls_open
from apps.vote.models import Vote
from .models import Request
from .positions import eligible_positions


def candidates():
    return Request.objects.select_related("student").filter(status="Approved", payment_status="Paid")


def post_request(request):
    positions = eligible_positions(request.student)
    if request.method == "POST":
        position = request.POST.get("position")
        if position not in positions.values():
            return HttpResponseBadRequest("Invalid position.")
        now = timezone.localtime()
        application, _ = Request.objects.get_or_create(student=request.student, defaults={
            "position": position, "status": "pending", "payment_status": "Pending",
            "date_of_submission": now.date(), "time_of_submission": now.time(),
        })
        if application.status == "pending" and application.payment_status != "Paid":
            return redirect(f"/request_voting/pay/{application.pk}")
        return redirect("/request_voting/view/")
    return render(request, "request_voting/request.html", {"positions": positions.values()})


def view_request_status(request):
    applications = Request.objects.filter(student=request.student)
    return render(request, "request_voting/view request status.html", {"s": applications})


def vw(request):
    return render(request, "request_voting/vwcndi.html", {"s": candidates()})


def uu(request):
    return render(request, "request_voting/vwcndistu.html", {"s": candidates()})


def manage_req(request):
    return render(request, "request_voting/mng request.html", {"s": Request.objects.select_related("student")})


def vpos(request):
    if not polls_open():
        return HttpResponseForbidden("Polling is closed.")
    return render(request, "request_voting/position.html", {"positions": eligible_positions(request.student)})


def vcand(request, idd):
    position = eligible_positions(request.student).get(idd)
    if not position:
        raise Http404
    if not polls_open():
        return HttpResponseForbidden("Polling is closed.")
    if Vote.objects.filter(student=request.student, vpost=position).exists():
        return HttpResponseForbidden("Already voted for this position.")
    return render(request, "request_voting/candidate_view.html", {"s": candidates().filter(position=position)})


@require_POST
def approve(request, idd):
    if not Request.objects.filter(pk=idd, status="pending", payment_status="Paid").update(status="Approved"):
        return HttpResponseBadRequest("A pending, paid application is required.")
    return redirect("/request_voting/mng request/")


@require_POST
def reject(request, idd):
    if not Request.objects.filter(pk=idd, status="pending").update(status="Rejected"):
        return HttpResponseBadRequest("A pending application is required.")
    return redirect("/request_voting/mng request/")


def post_payment(request, idd):
    application = get_object_or_404(Request, pk=idd, student=request.student, status="pending")
    if application.payment_status == "Paid":
        return redirect("/request_voting/view/")
    if request.method == "POST":
        request.session["application"] = idd
        return redirect("/payrazor/payment-form/")
    return render(request, "request_voting/payment_status.html")
