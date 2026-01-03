from .models import Attendance
from rest_framework import serializers


class AttendanceSerializer(serializers.ModelSerializer):
   start_time = serializers.TimeField(format="%I:%M %p", required=False)
   end_time = serializers.TimeField(format="%I:%M %p", required=False)
  
   class Meta:
    model = Attendance
    fields = "__all__"
    read_only_fields = ["employee", "date", "total_hours", "is_overtime", "is_present"]




class AttendanceSelfSerializer(serializers.ModelSerializer):
  class Meta:
    model = Attendance
    fields = ["date", "clock_in", "clock_out","is_overtime"]