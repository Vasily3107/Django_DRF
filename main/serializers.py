from rest_framework import serializers
from main.models import UserModel, PlayerModel, RegionModel, TaskModel

class UserSerializer(serializers.ModelSerializer):
    class Meta:
        model = UserModel
        fields = ('id', 'name')


class PlayerSerializer(serializers.ModelSerializer):
    class Meta:
        model = PlayerModel
        fields = ('id', 'name', 'level')


class RegionSerializer(serializers.ModelSerializer):
    class Meta:
        model = RegionModel
        fields = ('id', 'name')


class TaskSerializer(serializers.ModelSerializer):
    class Meta:
        model = TaskModel
        fields = ('id', 'name', 'status', 'reward', 'min_player_lvl', 'region_id', 'player_id')