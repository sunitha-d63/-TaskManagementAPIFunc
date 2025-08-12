from rest_framework import serializers
from django.utils import timezone
from .models import Task

class TaskSerializer(serializers.ModelSerializer):
    class Meta:
        model = Task
        fields = "__all__"
        read_only_fields = ("id", "created_at", "updated_at")

    def validate_due_date(self, value):
        """Ensure due_date (if provided) is not in the past."""
        if value and value < timezone.now().date():
            raise serializers.ValidationError("due_date cannot be in the past.")
        return value
