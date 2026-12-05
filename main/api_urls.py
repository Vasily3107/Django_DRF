from django.urls import path
from main import api_views

urlpatterns = [
    path('api/players/',          api_views.players, name='api_player_list'),
    path('api/players/<int:id>/', api_views.player, name='api_player'),
    path('api/regions/',          api_views.regions, name='api_region_list'),
    path('api/regions/<int:id>/', api_views.region, name='api_region'),
    path('api/tasks/',            api_views.tasks, name='api_task_list'),
    path('api/tasks/<int:id>/',   api_views.task, name='api_task'),
]
