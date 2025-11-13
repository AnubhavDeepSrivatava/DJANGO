# from django.shortcuts import render

# # Create your views here.
# # apps/tasks/views.py
# from rest_framework.views import APIView
# from rest_framework.response import Response
# from rest_framework import status
# from .services.task_services import get_all_tasks, get_task_by_id
# from .serializers import TaskSerializer

# class TaskListAPIView(APIView):
#     def get(self, request):
#         tasks = get_all_tasks()
#         serializer = TaskSerializer(tasks, many=True)
#         return Response(serializer.data, status=status.HTTP_200_OK)

# class TaskDetailAPIView(APIView):
#     def get(self, request, pk):
#         task = get_task_by_id(pk)
#         if not task:
#             return Response({'error': 'Task not found'}, status=status.HTTP_404_NOT_FOUND)
#         serializer = TaskSerializer(task)
#         return Response(serializer.data, status=status.HTTP_200_OK)
from rest_framework import generics
from .models import Task
from .serializers import TaskSerializer

class TaskListView(generics.ListCreateAPIView):
    queryset = Task.objects.all()
    serializer_class = TaskSerializer

class TaskDetailView(generics.RetrieveUpdateDestroyAPIView):
    queryset = Task.objects.all()
    serializer_class = TaskSerializer
