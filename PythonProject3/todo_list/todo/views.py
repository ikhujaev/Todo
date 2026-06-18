from django.shortcuts import render, redirect

from .forms import TodoForm
from .models import *

def task_list(request):
    tasks=Task.objects.all()
    form = TodoForm()
    if request.method == 'POST':
        form=TodoForm(request.POST)
        if form.is_valid():
            form.save()
            return redirect(task_list)
    return render(request, 'todo_list.html', {'tasks':tasks,'form':form})

def edit_task(request,pk):
    task=Task.objects.get(pk=pk)
    form = TodoForm(instance=task)
    if request.method == 'POST':
        form=TodoForm(request.POST,instance=task)
        if form.is_valid():
            form.save()
            return redirect('task_list')
    else:
        form=TodoForm(instance=task)
    return render(request, 'edit_task.html', {'form':form})

def delete_task(request,pk):
    task=Task.objects.get(pk=pk)
    task.delete()
    return redirect('task_list')




