from rest_framework import serializers
from .models import Task

class TaskSerializer(serializers.ModelSerializer):
    class Meta:
        model = Task        # Use your Task model
        fields = '__all__'  # Include all fields from your table
