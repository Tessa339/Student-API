from django.contrib import admin
from django.contrib.auth.models import Group, User
from .models import StudentRecord


@admin.register(StudentRecord)
class StudentRecordAdmin(admin.ModelAdmin):
    list_display = ['full_name', 'course', 'year_level', 'gpa', 'owner']
    list_filter = ['course', 'year_level']
    search_fields = ['full_name', 'course']


# Create Groups automatically when server starts
def create_groups():
    for group_name in ['Admin', 'Faculty', 'Student']:
        Group.objects.get_or_create(name=group_name)

create_groups()