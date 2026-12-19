from django.http import HttpResponseBadRequest
from django.shortcuts import redirect, render
from apps.rules.models import Rules

def post_rules(request):
    if request.method == 'POST':
        obj=Rules()
        obj.rules = request.POST.get("RULE", "").strip()
        if not 1 <= len(obj.rules) <= 45:
            return HttpResponseBadRequest("Enter 1 to 45 characters.")
        obj.save()
        return redirect("/temp/admin/")
    return render(request,'rules/rules.html')


def view_rules(request):
    obb = Rules.objects.all()
    context = {
        's': obb
    }
    return render(request,'rules/view rules.html',context)
