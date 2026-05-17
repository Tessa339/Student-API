from django.db import models
from django.contrib.auth.models import User


class StudentRecord(models.Model):
    """
    Represents a student's academic record.
    'owner' links the record to the Django User who is the student.
    """
    owner = models.ForeignKey(
        User,
        on_delete=models.CASCADE,
        related_name='student_records'
    )
    full_name = models.CharField(max_length=100)
    course = models.CharField(max_length=50)
    year_level = models.IntegerField()
    gpa = models.DecimalField(max_digits=4, decimal_places=2, default=0.00)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    def __str__(self):
        return f"{self.full_name} - {self.course} (Year {self.year_level})"

    class Meta:
        ordering = ['full_name']