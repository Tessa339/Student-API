from rest_framework import serializers
from .models import StudentRecord


class StudentRecordSerializer(serializers.ModelSerializer):
    # Shows the owner's username instead of just their ID
    owner_username = serializers.ReadOnlyField(source='owner.username')

    class Meta:
        model = StudentRecord
        fields = [
            'id',
            'owner',
            'owner_username',
            'full_name',
            'course',
            'year_level',
            'gpa',
            'created_at',
            'updated_at',
        ]
        # Owner is set automatically, not by the user
        read_only_fields = ['owner', 'created_at', 'updated_at']