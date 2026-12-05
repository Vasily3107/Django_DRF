from django.shortcuts import get_object_or_404
from rest_framework.decorators import api_view, permission_classes
from rest_framework.permissions import AllowAny
from rest_framework.response import Response

from main.models import PlayerModel, RegionModel, TaskModel
from main.serializers import PlayerSerializer, RegionSerializer, TaskSerializer


@api_view(['GET'])
@permission_classes([AllowAny])
def players(request):
    q = PlayerModel.objects.order_by('id')
    serializer = PlayerSerializer(q, many=True)
    return Response(serializer.data)

@api_view(['GET'])
@permission_classes([AllowAny])
def player(request, id):
    q = get_object_or_404(PlayerModel, pk=id)
    serializer = PlayerSerializer(q)
    return Response(serializer.data)


@api_view(['GET'])
@permission_classes([AllowAny])
def regions(request):
    q = RegionModel.objects.order_by('id')
    serializer = RegionSerializer(q, many=True)
    return Response(serializer.data)

@api_view(['GET'])
@permission_classes([AllowAny])
def region(request, id):
    q = get_object_or_404(RegionModel, pk=id)
    serializer = RegionSerializer(q)
    return Response(serializer.data)


@api_view(['GET'])
@permission_classes([AllowAny])
def tasks(request):
    q = TaskModel.objects.order_by('id')
    serializer = TaskSerializer(q, many=True)
    return Response(serializer.data)

@api_view(['GET'])
@permission_classes([AllowAny])
def task(request, id):
    q = get_object_or_404(TaskModel, pk=id)
    serializer = TaskSerializer(q)
    return Response(serializer.data)