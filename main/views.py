from django.http import HttpResponse


def home(request):
    return HttpResponse("<h1>Hello! My Django site is live.</h1>")
