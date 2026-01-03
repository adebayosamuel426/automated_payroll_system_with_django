from django.db import models
from users.models import MyUser
# Create your models here.

class Employee(models.Model):
  user = models.OneToOneField(MyUser, on_delete=models.CASCADE)
  employee_id = models.CharField(unique=True, max_length=10)
  department = models.CharField(max_length=50)
  position = models.CharField(max_length=50)
  date_joined = models.DateField(auto_now_add=True)
  salary = models.DecimalField(max_digits=10, decimal_places=2, default=0.00)
  hourly_rate = models.DecimalField(max_digits=8, decimal_places=2, default=0.00)
  is_active = models.BooleanField(default=True)
  def __str__(self):
    return f"{self.user.email} - {self.department}"