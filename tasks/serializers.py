from rest_framework import serializers
from .models import Task


class TaskSerializer(serializers.ModelSerializer):
    # owner только для чтения — берётся из токена
    owner = serializers.StringRelatedField(read_only=True)

    class Meta:
        model = Task
        fields = ['id', 'title', 'description', 'status', 'owner', 'assigned_to', 'created_at', 'updated_at']
        read_only_fields = ['id', 'owner', 'created_at', 'updated_at']

    def validate_status(self, value):
        allowed = [Task.STATUS_TODO, Task.STATUS_IN_PROGRESS, Task.STATUS_DONE]
        if value not in allowed:
            raise serializers.ValidationError(f'Статус должен быть одним из: {allowed}')
        return value
