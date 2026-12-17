from django.contrib import admin

from main.models import UserModel, PlayerModel, TaskModel, RegionModel

admin.site.register(UserModel)
admin.site.register(PlayerModel)
admin.site.register(TaskModel)
admin.site.register(RegionModel)
