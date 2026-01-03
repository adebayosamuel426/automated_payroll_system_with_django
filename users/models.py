from django.db import models
from authemail.models import EmailAbstractUser, EmailUserManager

# Create your models here.

class MyUser(EmailAbstractUser):
 ROLE_CHOICES = [
  ('super_admin', 'Super Admin'),
  ('admin', 'Admin'),
  ('employee', 'Employee')
 ]

 first_name = models.CharField("first name", null=False, blank=False, max_length=20)
 last_name = models.CharField("last name", null=False, blank=False, max_length=20)
 email = models.EmailField(unique=True)
 role = models.CharField( choices=ROLE_CHOICES, default="employee", max_length=20)
 image = models.ImageField(upload_to='profile_pictures/', blank=True, null=True)

 def save(self, *args, **kwargs):
  if self.role == "super_admin":
   self.is_staff = True
   self.is_superuser = True

  elif self.role == "admin":
   self.is_staff = True
   self.is_superuser = False

  else:
   self.is_staff = False
   self.is_superuser = False 
  super().save(*args, **kwargs)


 objects = EmailUserManager()
 