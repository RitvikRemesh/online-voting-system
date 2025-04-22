from django.shortcuts import render
from rules.models import Rules

# Create your views here.
def post_rules(request):
    if request.method == 'POST':
        obj=Rules()
        obj.rules=request.POST.get('RULE')
        obj.save()
    return render(request,'rules/rules.html')


def view_rules(request):
    obb = Rules.objects.all()
    context = {
        's': obb
    }
    return render(request,'rules/view rules.html',context)