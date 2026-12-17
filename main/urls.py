from django.contrib import admin
from django.urls import path

from main import views

urlpatterns = [
    path('', views.home, name='home'),

    path('register/', views.register, name='register'),
    path('login/', views.login, name='login'),
    path('log_out/', views.log_out, name='log_out'),

    path('players/', views.players, name='players'),
    path('my_players/', views.my_players, name='my_players'),
    path('players/<int:id>/', views.player_details, name='player_details'),
    path('players/add_player/', views.add_player, name='add_player'),
    path('players/update_player/<int:id>/', views.update_player, name='update_player'),
    path('players/delete_player/<int:id>/', views.delete_player, name='delete_player'),

    path('tasks/', views.tasks, name='tasks'),
    path('tasks/<int:id>/', views.task_details, name='task_details'),
    path('tasks/add_task/', views.add_task, name='add_task'),
    path('tasks/update_task/<int:id>/', views.update_task, name='update_task'),
    path('tasks/delete_task/<int:id>/', views.delete_task, name='delete_task'),

    path('regions/', views.regions, name='regions'),
    path('regions/<int:id>/', views.region_details, name='region_details'),
    path('regions/add_region/', views.add_region, name='add_region'),
    path('regions/update_region/<int:id>/', views.update_region, name='update_region'),
    path('regions/delete_region/<int:id>/', views.delete_region, name='delete_region'),
]