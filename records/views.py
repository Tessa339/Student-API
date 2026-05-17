from rest_framework import viewsets, permissions
from rest_framework.permissions import IsAuthenticated, IsAdminUser
from .models import StudentRecord
from .serializers import StudentRecordSerializer


# Custom permission: allows Admin and Faculty
class IsAdminOrFaculty(permissions.BasePermission):
    def has_permission(self, request, view):
        return request.user.groups.filter(
            name__in=['Admin', 'Faculty']
        ).exists()


# Custom permission: students can only see their own record
class IsOwner(permissions.BasePermission):
    def has_object_permission(self, request, view, obj):
        return obj.owner == request.user


class StudentRecordViewSet(viewsets.ModelViewSet):
    queryset = StudentRecord.objects.all()
    serializer_class = StudentRecordSerializer

    def get_permissions(self):
        if self.action in ['create', 'destroy']:
            # Only Admin can create or delete
            permission_classes = [IsAdminUser]
        elif self.action in ['update', 'partial_update']:
            # Admin and Faculty can update
            permission_classes = [IsAdminOrFaculty]
        else:
            # Anyone logged in can view
            permission_classes = [IsAuthenticated]
        return [permission() for permission in permission_classes]

    def get_queryset(self):
        user = self.request.user
        # Admins and Faculty see all records
        if user.is_staff or user.groups.filter(
            name__in=['Admin', 'Faculty']
        ).exists():
            return StudentRecord.objects.all()
        # Students only see their own record
        return StudentRecord.objects.filter(owner=user)

    def perform_create(self, serializer):
        # Automatically set owner to the logged-in user
        serializer.save(owner=self.request.user)