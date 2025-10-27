from django.shortcuts import render, redirect
from .models import Todo
from .forms import TaskForm

# Create your views here.

def index(request):
  return render(request, 'index.html')

# create
def task_create_view(request):
  form = TaskForm()
  if request.method == 'POST':
    form = TaskForm(request.POST)
    if form.is_valid():
      form.save()
      return redirect('task_list')
  return render(request, 'task_form.html', {'form': form})

# read
def task_list_view(request):
  tasks = Todo.objects.all()
  return render(request, 'task_list.html', {'tasks': tasks})

# update
def task_update_view(request, task_id):
  task = Todo.objects.get(task_id=task_id)
  form = TaskForm(instance=task)
  if request.method == 'POST':
    form = TaskForm(request.POST, instance=task)
    if form.is_valid():
      form.save()
      return redirect('task_list')
  return render(request, 'task_form.html', {'form':form})

# delete
def task_delete_view(request, task_id):
  task = Todo.objects.get(task_id=task_id)
  if request.method == 'POST':
    task.delete()
    return redirect('task_list')
  return render(request, 'task_confirm_delete.html', {'task':task})

# progress (toggle)
def task_complete_view(request, task_id):
  task = Todo.objects.get(task_id=task_id)
  task.progress = not task.progress
  task.save()
  return redirect('task_list')
