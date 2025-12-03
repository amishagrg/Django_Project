from django.db import models
from django.contrib.auth.models import AbstractBaseUser, BaseUserManager, PermissionsMixin

# These are used for:

# Creating database tables (models)

# Creating a custom user (AbstractBaseUser)

# Handling permissions (PermissionsMixin)

# Managing users (BaseUserManager)
#------------------------------------------------

# Existing model (paila kai)

class Department(models.Model):
    name = models.CharField(max_length=50)

    def __str__(self):
        return self.name


class Student(models.Model):
    department = models.ForeignKey(Department, on_delete=models.SET_NULL, null=True)
    first_name = models.CharField(max_length=30)
    last_name = models.CharField(max_length=30)
    age = models.IntegerField(null=True)

    def __str__(self):
        return f"{self.first_name}"


# Custom User manager - This class tells django how to create users and superusers

class CustomUserManager(BaseUserManager):

    def create_user(self, email, phone_number, password=None, **extra_fields): # creating a normal user
        if not email: # if email is missing
            raise ValueError("The Email field must be set")

        email = self.normalize_email(email)
        user = self.model( # then, it creates the user
            email=email,
            phone_number=phone_number,
            **extra_fields
        )

        user.set_password(password)
        user.save(using=self._db) # saves encrypted password to database
        return user

    def create_superuser(self, email, phone_number, password=None, **extra_fields): # creating a superuser(admin)
        extra_fields.setdefault("is_staff", True)
        extra_fields.setdefault("is_superuser", True)
        extra_fields.setdefault("is_active", True)

        if extra_fields.get("is_staff") is not True:
            raise ValueError("Superuser must have is_staff=True")

        if extra_fields.get("is_superuser") is not True:
            raise ValueError("Superuser must have is_superuser=True")

        return self.create_user(email, phone_number, password, **extra_fields)


# Custom User model- My user table

class CustomUser(AbstractBaseUser, PermissionsMixin): # This creates our own User table in the database.

    email = models.EmailField(unique=True)
    phone_number = models.CharField(max_length=15, unique=True)

    photo = models.ImageField(upload_to='photos/', unique=True, null=True, blank=True)
    profile_picture = models.ImageField(upload_to='profile_pics/', null=True, blank=True)

    is_active = models.BooleanField(default=True)
    is_staff = models.BooleanField(default=False)

    date_joined = models.DateTimeField(auto_now_add=True)

    objects = CustomUserManager() # replacing Django’s default manager with our own.

    USERNAME_FIELD = 'email' # This tells Django to use EMAIL to login
    REQUIRED_FIELDS = ['phone_number']

    def __str__(self):
        return self.email
