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

2) Base User Model
- Base User Model means the basic user model that Django uses for authentication.

# In django, the built-in base user class is:
```python
AbstractBaseUser
```
So,
✅ Base user model = AbstractBaseUser
It contains the core features of a user, such as:

- password

- last login

- authentication logic

But it does NOT contain:

- username

- email

- first name, etc.

We must add those fields ourself.

3) ABC User Model: An abstract base class for the User model

# Note = A Base User Model in Django is a custom user model created using the AbstractBaseUser class. An ABC (Abstract Base Class) User Model refers to the same concept, where the user model is built from the AbstractBaseUser instead of the default Django User, allowing full customization such as login using email instead of username.
