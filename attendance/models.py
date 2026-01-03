from django.db import models
from employee.models import Employee 
from decimal import Decimal
from datetime import datetime, time
from django.utils import timezone
# Create your models here.

class Attendance (models.Model):
  employee = models.ForeignKey(Employee, on_delete=models.CASCADE,related_name="attendee_records" )
  date = models.DateField(auto_now_add=True)
  start_time = models.TimeField(null=True,blank=True)
  end_time = models.TimeField(null=True, blank=True)
  clock_in = models.DateTimeField(null=True, blank=True)
  clock_out = models.DateTimeField(null=True, blank=True)
  total_hours = models.DecimalField(max_digits=5, decimal_places=2, default=0.00 )
  is_present = models.BooleanField(default=True)
  is_late = models.BooleanField(default=False)
  is_overtime = models.BooleanField(default=False)


  class Meta:
    constraints = [
    models.UniqueConstraint(
      fields=["employee", "date"],
      name = "unique_attendance_per_employee_per_day"
    )
  ]
  ordering = ["-date"]
  def calculate_hours(self):
    if self.clock_in or self.clock_out:
      return Decimal(0.00) 
    
    if self.start_time:
      shift_time = datetime.combine(self.date, self.start_time)
      shift_time = timezone.make_aware(shift_time)
      
      time_start = max(shift_time, self.clock_in)
    else:
      time_start = self.clock_in
    duration = self.clock_out - time_start
    hours = Decimal(duration.total_seconds()) /Decimal(3600)
    return round(hours, 2)
 

  
  def check_late(self):
    if not self.clock_in or self.start_time:
      return False

    return self.clock_in.time() > self.start_time
  
    
  
  def save(self, *args, **kwargs):
    
      self.total_hours = self.calculate_hours()
      
      self.is_overtime = self.total_hours > 8

      super().save(*args, **kwargs)


  def __str__(self):
    return f"{self.employee.user.email} : {self.date}"





