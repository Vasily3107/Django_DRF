from django import forms

from main.models import PlayerModel, RegionModel, TaskModel

class PlayerForm(forms.ModelForm):
	class Meta:
		model = PlayerModel
		fields = [
			'name',
            'level',
			]

class RegionForm(forms.ModelForm):
	class Meta:
		model = RegionModel
		fields = [
			'name',
			]

class TaskForm(forms.ModelForm):
	class Meta:
		model = TaskModel
		fields = [
			'name',
			'reward',
			'min_player_lvl',
			'region_id',
			]