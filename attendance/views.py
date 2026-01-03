from django.shortcuts import render, get_object_or_404
from rest_framework import permissions, viewsets, status
from .models import Attendance
from employee.models import Employee
from .serialisers import AttendanceSerializer, AttendanceSelfSerializer
from rest_framework.decorators import action
from rest_framework.response import Response
from django.utils import timezone

# Create your views here.
class AttendanceViews(viewsets.ModelViewSet):
  queryset = Attendance.objects.all()
  serializer_class = AttendanceSerializer
  permission_classes = [permissions.IsAdminUser]



class AttendanceSelfViews(viewsets.GenericViewSet):
  serializer_class = AttendanceSelfSerializer
  permission_classes = [permissions.IsAuthenticated]

  def get_employee(self, request):
    return get_object_or_404(Employee,user=request.user)

  @action(detail=False, methods=["post"])
  def clock_in(self, request):
    employee = self.get_employee(request)
    date = timezone.now().date()

    attendance, created = Attendance.objects.get_or_create(employee=employee, date=date)

    if attendance.clock_in:
      return Response(
        {"error": "user already clocked in"},
        status=status.HTTP_400_BAD_REQUEST
      )
    attendance.clock_in = timezone.now()
    attendance.save()
    return Response({"message": "user successfully clocked in"}, status=status.HTTP_201_CREATED)
  
  @action(detail=False, methods=["post"])
  def clock_out(self, request):
    employee = self.get_employee(request)
    date = timezone.now().date()
    
    try:
      attendance = Attendance.objects.get(employee=employee, date=date)

    except Attendance.DoesNotExist:
      return Response({
        "message": "you have not clocked in"
      }, status=status.HTTP_400_BAD_REQUEST)
    
    if attendance.clock_out:
      return Response({"message": "you have clocked out already"})
    
    attendance.clock_out = timezone.now()
    attendance.save()
    return Response({"message": "user successfully clocked out"})

  @action(detail=False, methods=["get"])
  def me(self, request):
    employee = self.get_employee(request)
    start = request.query_params.get("start")
    end = request.query_params.get("end")
    attendance = Attendance.objects.filter(employee=employee)

    if start and end:
      attendance = attendance.filter(date__rage=[start, end])
    serializer = self.get_serializer(attendance, many=True)
    return Response(serializer.data, status=status.HTTP_200_OK)


      

    
