from django.http import HttpResponse


def temporary_home(request):
    return HttpResponse("Mystale project started successfully.")