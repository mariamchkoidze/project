from django.shortcuts import render

# python variable that contains a list of tasks
tasks = ["foo", "bar", "baz "]


# Create your views here.
def index(request):
    return render(request, "tasks/index.html", {"tasks": tasks})


def add(request):
    return render(request, "tasks/add.html")
