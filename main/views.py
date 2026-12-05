from django.shortcuts import get_object_or_404, render, redirect

from main.forms import PlayerForm, TaskForm, RegionForm

from main.models import PlayerModel, TaskModel, RegionModel

def home(request):
    return render(request, 'main/index.html')

def players(request):
    q = PlayerModel.objects.all()
    return render(request, 'main/players.html', {'games': q})
def player_details(request, id):
    q = get_object_or_404(PlayerModel, id=id)
    return render(request, 'main/player_details.html', {'game': q})
def add_player(request):
    if request.method == 'POST':
        form = PlayerForm(request.POST)
        if form.is_valid():
            form.save()
            return redirect('players')
    else:
        form = PlayerForm()
    return render(request, 'main/add_player.html', {'form': form})
def update_player(request, id):
    q = get_object_or_404(PlayerModel, id=id)
    if request.method == 'POST':
        form = PlayerForm(request.POST, instance=q)
        if form.is_valid():
            form.save()
            return redirect('players')
    else:
        form = PlayerForm(instance=q)
    return render(request, 'main/update_player.html', {'form': form, 'game': q})
def delete_player(request, id):
    q = get_object_or_404(PlayerModel, id=id)
    q.delete()
    return redirect('players')



def tasks(request):
    q = TaskModel.objects.all()
    return render(request, 'main/tasks.html', {'games': q})
def task_details(request, id):
    q = get_object_or_404(TaskModel, id=id)
    return render(request, 'main/task_details.html', {'game': q})
def add_task(request):
    if request.method == 'POST':
        form = TaskForm(request.POST)
        if form.is_valid():
            form.save()
            return redirect('tasks')
    else:
        form = TaskForm()
    return render(request, 'main/add_task.html', {'form': form})
def update_task(request, id):
    q = get_object_or_404(TaskModel, id=id)
    if request.method == 'POST':
        form = TaskForm(request.POST, instance=q)
        if form.is_valid():
            form.save()
            return redirect('tasks')
    else:
        form = TaskForm(instance=q)
    return render(request, 'main/update_task.html', {'form': form, 'game': q})
def delete_task(request, id):
    q = get_object_or_404(TaskModel, id=id)
    q.delete()
    return redirect('tasks')



def regions(request):
    q = RegionModel.objects.all()
    return render(request, 'main/regions.html', {'games': q})
def region_details(request, id):
    q = get_object_or_404(RegionModel, id=id)
    return render(request, 'main/region_details.html', {'game': q})
def add_region(request):
    if request.method == 'POST':
        form = RegionForm(request.POST)
        if form.is_valid():
            form.save()
            return redirect('regions')
    else:
        form = RegionForm()
    return render(request, 'main/add_region.html', {'form': form})
def update_region(request, id):
    q = get_object_or_404(RegionModel, id=id)
    if request.method == 'POST':
        form = RegionForm(request.POST, instance=q)
        if form.is_valid():
            form.save()
            return redirect('regions')
    else:
        form = RegionForm(instance=q)
    return render(request, 'main/update_region.html', {'form': form, 'game': q})
def delete_region(request, id):
    q = get_object_or_404(RegionModel, id=id)
    q.delete()
    return redirect('regions')