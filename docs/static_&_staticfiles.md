1) Static and Static files
- static = non changeable files and folders.
- non- changeable means file ma nai gayera change gardenam,once written they won't change within Django.
- template was dynamic tarw static files are not dynamic.

## Examples of static files of type txt files:- css files, js files, images, videos, audio.

# Django ma static file kina chaiyo?
- In Django, static files are used for the design and front-end of the website

                    {% load static %} <--
django project --> Template
### Note= Template load hunu aghi it strictly loads static.

✅ What does {% load static %} mean?
```python
{% load static %}
```
- Note= This line tells Django that this template will use static files so, load the static file system first.
- It is a template tag that enables the {% static %} function inside our HTML file.

## Without it:
```
<link rel="stylesheet" href="{% static 'style.css' %}">
```
This will not work.

# Command= python manage.py collectstatic
- collectstatic le pailai bhako static files(django ko admin panel ko css, js lai) ra naya static files lai collect gardinxa.

2) What is the Base User Model in Django?
- Django already gives us a ready-made user model:
```python
from django.contrib.auth.models import User
```
This default user model already has:- username, password, email, first_name, last_name, is_staff, is_superuser.
# This is called the base (default) user model.
It is quick to use but not very flexible.

# Problem:
We must log in using username, not email.

3) What is AbstractBaseUser?
- AbstractBaseUser is like an empty user template given by Django.
- It only gives us password  system,last login and basic authentication tools but it doesnot give us username, email, first_name, last_name. We must define those ourself. 
That is why you can make:

- Email as username ✅

- Phone number login ✅

- Add photo, profile picture ✅
So:

AbstractBaseUser gives us FREEDOM to create our own user system.

![alt text](image-4.png)

# Why are we using AbstractBaseUser?

Because our requirement is:

✅ Email must be unique
✅ Login using email
✅ Phone number
✅ Photo
✅ Profile picture

- Default model cannot do this easily.

# Note= The base user model is Django’s default built-in user model, while AbstractBaseUser is an abstract class that allows ua to create a fully customized user model.

# What does .setdefault() mean?
.setdefault(KEY, VALUE) means: If this key does not already exist, then add it with this default value.
so,
```python
extra_fields.setdefault("is_staff", True)
```
means:
If “is_staff” is missing, then set it to True

Same with:

- is_superuser = True

- is_active = True

✅ So this line forces the admin to have admin powers

## Why is this important?

An admin (superuser) MUST have:

![alt text](image-3.png)
If any is False → they won't be a real admin

# Code explanation of app1 /models.py
This code creates a custom user system in Django where users log in using their email instead of a username. The CustomUserManager class tells Django how to create normal users and superusers. In create_user, it checks if an email is provided, normalizes it, creates the user with the email and phone number, encrypts the password, and saves the user to the database. In create_superuser, it automatically sets important admin fields like is_staff, is_superuser, and is_active to True so the user can access the admin panel. The CustomUser model is your actual user table in the database. It stores a unique email, unique phone number, optional photo and profile picture, and status fields like is_active and is_staff. The line objects = CustomUserManager() connects this model to your custom manager. USERNAME_FIELD = 'email' tells Django to use email for login, and REQUIRED_FIELDS makes phone number required when creating a superuser. Finally, the __str__ method returns the user’s email so that each user is shown clearly by email in the Django admin and other places.

4)  __str__ method
- We create an object in Python (like a student, product, user, etc.). Python does not know how to show it in text form unless we tell it. That’s what __str__() does — it tells Python how to print our object in words.

## Without __str__
```python
class Student:
    name = "Aisha"

s = Student()
print(s)
```

Output will look ugly like:

```python
<__main__.Student object at 0x000001>
```

Python doesn’t know how to nicely show the object.

## With __str__
```python
class Student:
    def __init__(self, name):
        self.name = name

    def __str__(self):
        return self.name

s = Student("Aisha")
print(s)
```

Output:
```
Aisha
```
✅ Now Python knows what to show when you print the object.