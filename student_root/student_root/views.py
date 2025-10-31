
from django.shortcuts import HttpResponse   

def root(request):
    return HttpResponse("<h1>This is Root Page</h1>")