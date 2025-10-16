from django.shortcuts import render
from rest_framework.authentication import BasicAuthentication
from rest_framework.permissions import IsAuthenticated
from rest_framework import viewsets
from rest_framework.decorators import action
from rest_framework.response import Response
from .models import Sprint, Task
from .serializers import SprintSerializer, TaskSerializer

class SprintViewSet(viewsets.ModelViewSet):
    authentication_classes = [BasicAuthentication]   # Add this
    permission_classes = [IsAuthenticated]           # Add this
    queryset = Sprint.objects.all()
    serializer_class = SprintSerializer

class TaskViewSet(viewsets.ModelViewSet):
    authentication_classes = [BasicAuthentication]   # Add this
    permission_classes = [IsAuthenticated]           # Add this
    queryset = Task.objects.all()
    serializer_class = TaskSerializer

    @action(detail=False, methods=['get'], url_path='by-user/(?P<user_id>\d+)')
    def by_user(self, request, user_id=None):
        tasks = Task.objects.filter(assignee__id=user_id)
        serializer = self.get_serializer(tasks, many=True)
        return Response(serializer.data)

    @action(detail=False, methods=['get'], url_path='by-sprint/(?P<sprint_id>\d+)')
    def by_sprint(self, request, sprint_id=None):
        tasks = Task.objects.filter(sprint__id=sprint_id)
        serializer = self.get_serializer(tasks, many=True)
        return Response(serializer.data)


