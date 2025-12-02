1) Virtual environment
A virtual environment is a seperate, isolated workspace where we can install python packages without affecting our system wide python installation or other projects.

# 1) To create a virtual environment
```python
python -m venv env
```

This will create a folder named env. We can give other names as well instead of env. Example; myvenv, project_env, django_env

# 2) To activate virtual environment
```python
env\Scripts\activate
```

Whatever name we give, we must use that name when activating. Example; if my name is myvenv then,

```python
myvenv\Scripts\activate
```

# 3) After activating virtual environment, the next is to install django using:

```python
pip install django
```

# 4) To create a new django project inside the current directory(folder) instead of creating a new folder for it.

```python
django-admin startproject myproject .
```
✅ Meaning

- django-admin startproject → creates a new Django project.

- myproject → my project name.

-  . → create the project in the current directory.

* Without the dot
```python
django-admin startproject myproject
```

This creates:-
![start-project](image-1.png)

## It creates a new folder named myproject and puts project files inside it.

* With the dot
```python
django-admin startproject myproject .
```
## This means “use this current folder for the project files". So no extra folder is created. Files go directly into our current directory:

![alt text](image-2.png)

# To deactivate
```python
> deactivate
```

2) Django Admin Panel

# Note= python ko sabai command manage.py le manage garxa

# To create an admin (superuser) account for admin panel
- django admin panel janw super user create garyo.

```python
python manage.py createsuperuser
```
- admin panel login garna username ra password chaiyo.

- django ko admin panel ma kk dekauni tyo kura in admin.py

✅ What is a Superuser?

A superuser(admin) is a special user in Django who has:

- Full access to the Django admin panel

- Permission to add, edit, delete any data

- Permission to manage all users

- Permission to manage all models

- Access to anything in the backend

3)  ORM
ORM (Object-Relational Mapping) is a technique that allows us to interact with our database using Python code instead of SQL queries.
# Note= python ma sabai kura object ho


# Creates SQl code inside migration files
-  It does not create tables.
- It only prepares the SQL instructions.

```python
python manage.py makemigrations
```

# Executes the SQL code and creates/updates tables in the database
- This command runs the SQL instructions created by makemigrations.
- It actually creates the tables in the database.

```python
python manage.py migrate
```

# Note= kunai kura optional cha bhane null= true rakne
