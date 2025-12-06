from django.shortcuts import render
from institution.models import Institution

def inicial(request):
    institution = Institution.objects.all()
    contexto = {
        'inst_list': institution
    }

    return render(
        request,
        'institution/index.html',
        contexto
    )
