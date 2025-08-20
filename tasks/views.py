from django.shortcuts import render
from django.http import HttpResponse
from tasks.forms import TaskForm, TaskModelForm
from tasks.models import Employee,Task



def manager_dashboard(request):
    return render(request, "dashboard/manager-dashboard.html")

def user_dashboard(request):
    return render(request, "dashboard/user-dashboard.html")

def create_task(request):
    # employees= Employee.objects.all()
    form = TaskModelForm()

    if request.method == "POST":
        form = TaskModelForm(request.POST)
        if form.is_valid():
            """For Django ModelForm"""
            form.save()

            return render(request,'task_form.html', {"form":form, "message": "task is added succesfully"})
 
    context = {"form": form}
    return render(request,"task_form.html",context)

def view_task(request):
    #retrive all data from task model
    tasks = Task.objects.all()
    return render(request, "show_task.html", {"tasks": tasks})