from django.contrib import admin
from django.contrib.auth.admin import UserAdmin

# Register your models here.
from .models import Student, Department

# register Student model
admin.site.register(Student)
admin.site.register(Department)

