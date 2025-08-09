from django.shortcuts import render
from django.http import HttpResponse


def home(request):
    return HttpResponse("Welcome to the tasks management system")

def contact(request):
    return HttpResponse("This is contact page")

def show_task(request):
    return HttpResponse("This is task page")