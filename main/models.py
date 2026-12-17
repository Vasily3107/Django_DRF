from django.db import models
from django.core.validators import MinValueValidator
from django.utils.translation import gettext_lazy as enum_text


class UserModel(models.Model):
    name = models.CharField(max_length=100, unique=True)
    password = models.CharField(max_length=100)
    def __str__(self):
        return f'{self.name}'
    def __repr__(self):
        return self.__str__()
class LogInUserModel(models.Model):
    name = models.CharField(max_length=100)
    password = models.CharField(max_length=100)


class PlayerModel(models.Model):
    name = models.CharField(max_length=100)
    level = models.IntegerField(default=0, validators=[MinValueValidator(0)])

    user_id = models.ForeignKey(UserModel, on_delete=models.CASCADE, null=True, default=None)

    def __str__(self):
        return f'{self.name} ({self.level} lvl) [used_id={self.user_id}]'
    def __repr__(self):
        return self.__str__()


class RegionModel(models.Model):
    name = models.CharField(max_length=100)

    def __str__(self):
        return f'{self.name}'
    def __repr__(self):
        return self.__str__()


class TaskModel(models.Model):
    class Status(models.TextChoices):
        OPEN = 'open', enum_text('Open')
        ACTIVE = 'active', enum_text('Active')
        COMPLETED = 'completed', enum_text('Completed')

    name = models.CharField(max_length=100)
    status = models.CharField(choices=Status, default=Status.OPEN)
    reward = models.IntegerField(validators=[MinValueValidator(1)])
    min_player_lvl = models.IntegerField(validators=[MinValueValidator(0)], default=0)

    region_id = models.ForeignKey(RegionModel, on_delete=models.CASCADE, related_name='tasks')
    player_id = models.ForeignKey(PlayerModel, on_delete=models.SET_NULL, related_name='tasks', null=True, blank=True)

    def __str__(self):
        return f'{self.name} ({self.status}, player={self.player_id}, region={self.region_id})'
    def __repr__(self):
        return self.__str__()