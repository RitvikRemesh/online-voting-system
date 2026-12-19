from itertools import groupby

from django.db.models import Count
from django.http import HttpResponse, HttpResponseForbidden
from django.shortcuts import get_object_or_404, redirect, render

from apps.request_voting.positions import eligible_positions
from apps.request_voting.views import candidates
from apps.schedule.views import polls_open
from .models import Vote


def post_vote(request, idd):
    candidate = get_object_or_404(candidates(), pk=idd)
    if not polls_open() or candidate.position not in eligible_positions(request.student).values():
        return HttpResponseForbidden("Voting unavailable for this position.")
    if request.method == "POST":
        _, created = Vote.objects.get_or_create(
            student=request.student, vpost=candidate.position,
            defaults={"request": candidate, "vote": "voted"},
        )
        if not created:
            return HttpResponse("Already voted for this position.", status=409)
        return redirect("/request_voting/position/")
    return render(request, "vote/vote.html", {"b": candidate})


def results(request):
    rows = candidates().annotate(total=Count("vote")).order_by("position", "-total", "pk")
    groups = []
    for position, candidates_for_position in groupby(rows, key=lambda row: row.position):
        entries = list(candidates_for_position)
        total = sum(row.total for row in entries)
        for row in entries:
            row.share = 100 * row.total / total if total else 0
        groups.append((position, total, entries))
    base = "temp/main " + request.session["role"] + ".html"
    return render(request, "vote/results.html", {"groups": groups, "base": base})
