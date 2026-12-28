from django.shortcuts import render
from .models import Talent, TalentWork


def talent_list(request):
    talents = Talent.objects.all()
    return render(request, 'talent/talent_list.html', {'talents': talents})


def talent_detail(request, talent_id):
    talent = Talent.objects.get(id=talent_id)
    return render(request, 'talent/talent_detail.html', {'talent': talent})


def talent_work_detail(request, work_id):
    work = TalentWork.objects.get(id=work_id)
    return render(request, 'talent/talent_work_detail.html', {'work': work})
