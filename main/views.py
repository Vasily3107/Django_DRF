from django.shortcuts import get_object_or_404, render, redirect

from main.forms import UserForm, LoginForm, PlayerForm, TaskForm, RegionForm

from main.models import UserModel, PlayerModel, TaskModel, RegionModel

def __get_user_name(request):
    return request.session.get('name')

def home(request):
    return render(request, 'main/index.html', {'name': __get_user_name(request)})



def register(request):
    if request.method == 'POST':
        form = UserForm(request.POST)
        if form.is_valid():
            form.save()
            user = UserModel.objects.get(name=form.data['name'])
            request.session['name'] = form.data['name']
            request.session['user_id'] = user.id
            return redirect('home')
    else:
        form = UserForm()
    return render(request, 'main/register.html', {'form': form})
def login(request):
    if request.method == 'POST':
        form = LoginForm(request.POST)
        if form.is_valid():
            if (user := UserModel.objects.get(name=form.data['name'])) and user.password == form.data['password']:
                request.session['name'] = form.data['name']
                request.session['user_id'] = user.id
                return redirect('home')
            return render(request, 'main/login.html', {'form': form, 'error': True})
    else:
        form = LoginForm()
    return render(request, 'main/login.html', {'form': form})
def log_out(request):
    request.session.flush()
    return render(request, 'main/index.html')



def players(request):
    q = PlayerModel.objects.all()
    return render(request, 'main/players.html', {'games': q, 'name': __get_user_name(request)})
def my_players(request):
    q = PlayerModel.objects.filter(user_id=request.session['user_id'])
    return render(request, 'main/players.html', {'games': q, 'name': __get_user_name(request), 'my_players': True})
def player_details(request, id):
    q = get_object_or_404(PlayerModel, id=id)
    return render(request, 'main/player_details.html', {'game': q, 'name': __get_user_name(request)})
def add_player(request):
    if request.method == 'POST':
        form = PlayerForm(request.POST)
        if form.is_valid():
            player: PlayerModel = form.save()
            player.user_id = UserModel.objects.get(id=request.session['user_id'])
            player.save()
            return redirect('players')
    else:
        form = PlayerForm()
    return render(request, 'main/add_player.html', {'form': form, 'name': __get_user_name(request)})
def update_player(request, id):
    q = get_object_or_404(PlayerModel, id=id)
    if request.method == 'POST':
        form = PlayerForm(request.POST, instance=q)
        if form.is_valid():
            form.save()
            return redirect('players')
    else:
        form = PlayerForm(instance=q)
    return render(request, 'main/update_player.html', {'form': form, 'game': q, 'name': __get_user_name(request)})
def delete_player(request, id):
    q = get_object_or_404(PlayerModel, id=id)
    q.delete()
    return redirect('players')



def tasks(request):
    q = TaskModel.objects.all()
    return render(request, 'main/tasks.html', {'games': q, 'name': __get_user_name(request)})
def task_details(request, id):
    q = get_object_or_404(TaskModel, id=id)
    return render(request, 'main/task_details.html', {'game': q, 'name': __get_user_name(request)})
def add_task(request):
    if request.method == 'POST':
        form = TaskForm(request.POST)
        if form.is_valid():
            form.save()
            return redirect('tasks')
    else:
        form = TaskForm()
    return render(request, 'main/add_task.html', {'form': form, 'name': __get_user_name(request)})
def update_task(request, id):
    q = get_object_or_404(TaskModel, id=id)
    if request.method == 'POST':
        form = TaskForm(request.POST, instance=q)
        if form.is_valid():
            form.save()
            return redirect('tasks')
    else:
        form = TaskForm(instance=q)
    return render(request, 'main/update_task.html', {'form': form, 'game': q, 'name': __get_user_name(request)})
def delete_task(request, id):
    q = get_object_or_404(TaskModel, id=id)
    q.delete()
    return redirect('tasks')



def regions(request):
    q = RegionModel.objects.all()
    return render(request, 'main/regions.html', {'games': q, 'name': __get_user_name(request)})
def region_details(request, id):
    q = get_object_or_404(RegionModel, id=id)
    return render(request, 'main/region_details.html', {'game': q, 'name': __get_user_name(request)})
def add_region(request):
    if request.method == 'POST':
        form = RegionForm(request.POST)
        if form.is_valid():
            form.save()
            return redirect('regions')
    else:
        form = RegionForm()
    return render(request, 'main/add_region.html', {'form': form, 'name': __get_user_name(request)})
def update_region(request, id):
    q = get_object_or_404(RegionModel, id=id)
    if request.method == 'POST':
        form = RegionForm(request.POST, instance=q)
        if form.is_valid():
            form.save()
            return redirect('regions')
    else:
        form = RegionForm(instance=q)
    return render(request, 'main/update_region.html', {'form': form, 'game': q, 'name': __get_user_name(request)})
def delete_region(request, id):
    q = get_object_or_404(RegionModel, id=id)
    q.delete()
    return redirect('regions')