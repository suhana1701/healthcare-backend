from django.http import HttpResponse


def index(request):
    return HttpResponse("Healthcare backend is running.")
