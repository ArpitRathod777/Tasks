# Create your models here.
import uuid
from django.db import models

class Department(models.Model):
    id = models.UUIDField(primary_key=True, default=uuid.uuid4, editable=False)
    name = models.CharField(max_length=100)

class Employee(models.Model):
    id = models.AutoField(primary_key=True)
    name = models.CharField(max_length=100)
    baseSalary = models.IntegerField(default=0)
    department = models.ForeignKey(Department, on_delete=models.CASCADE)

class LeaveApplication(models.Model):
    employee = models.ForeignKey(Employee, on_delete=models.CASCADE)
    month = models.CharField(max_length=20)
    year = models.CharField(max_length=4)
    leaves = models.IntegerField(default=0)

    class Meta:
        unique_together = ('employee', 'month', 'year')
