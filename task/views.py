from django.shortcuts import get_object_or_404, redirect, render
from .models import Task
from .forms import TaskForm

# Create your views here.

def index(request):
    form = TaskForm()
    if request.method == "POST":
        form = TaskForm(request.POST)
        if form.is_valid():
            form.save()
            return redirect("index")
    tasks = Task.objects.all()   #Afficher tous les formulaire
    context = {
        "tasks": tasks,
        "task_form": form
    }
    return render(request, 'index.html', context)

def update(request, pk):
    task = get_object_or_404(Task, id=pk)
    form = TaskForm(instance=task)
    if request.method == "POST":
        form = TaskForm(request.POST, instance=task)
        if form.is_valid():
            form.save()
            return redirect("index")
    return render(request, "update.html", {"edit_task_form": form})

def delete(request, pk):
    task = get_object_or_404(Task, id=pk)
    # if request.method == "POST":
    task.delete()
    return redirect("index")
    # return render(request, "delete.html", {"task":task})
