from rest_framework import serializers
from .models import Task

class TaskSerializer(serializers.ModelSerializer):
    class Meta:
        model = Task
        fields = "__all__"

    def update(self, instance, validated_data):
        if validated_data.get("status") == Task.TaskStatus.COMPLETED:
            report = validated_data.get("completion_report")
            hours = validated_data.get("worked_hours")
            if not report or hours is None:
                raise serializers.ValidationError(
                    "completion_report and worked_hours are required when completing a task."
                )
        return super().update(instance, validated_data)