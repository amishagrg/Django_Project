from django.db import models

# Create your models here.


class Department(models.Model):
    name = models.CharField(max_length=50)

    def __str__(self):
        return self.name


class Student(models.Model):
    # department = models.ForeignKey(Department, on_delete=models.CASCADE, null=True)
    # department = models.ForeignKey(Department, on_delete=models.PROTECT, null=True)
    department = models.ForeignKey(Department, on_delete=models.SET_NULL, null=True)
    first_name = models.CharField(max_length=30)
    last_name = models.CharField(max_length=30)
    age = models.IntegerField(null=True)

    def __str__(self):
        return f"{self.first_name}"
