from django.shortcuts import render
from rest_framework import viewsets, permissions, status
from .models import Employee
from rest_framework.decorators import action
from .serializers import EmployeeSerializer
from rest_framework.response import Response
# Create your views here.

class EmployeeViewSet(viewsets.ModelViewSet):
  queryset = Employee.objects.all()
  serializer_class = EmployeeSerializer
  permission_classes = [permissions.IsAdminUser]

  @action(detail=False, methods=["get"], url_path='me', permission_classes=[permissions.IsAuthenticated])

  def me(self, request):
    try:
      employee= Employee.objects.get(user=request.user)
    except Employee.DoesNotExist:
      return Response({"detail": "Employee profile not created yet"},
            status=status.HTTP_404_NOT_FOUND)
    serializer = self.get_serializer(employee)
    return Response(serializer.data)



