# Normalization
Normalization is a process used in databases to organize data in such a way that:

- There is no repetition (redundancy)

- Data becomes consistent and accurate

- The database becomes efficient to update, insert, and delete

Note= Normalization means breaking large tables into smaller related tables to remove duplicate data and improve data quality.

## Benefits of Normalization:
1. Reduces Data Redundancy

No repeated data → reduces storage and makes data cleaner.

2. Avoids Update, Insert, and Delete Anomalies

Update anomaly – change data in one place, it reflects everywhere

Insert anomaly – you can insert records without unnecessary data

Delete anomaly – deleting one record does not delete important linked data

3. Improves Data Consistency

Same piece of information is stored only once → fewer chances of mistakes.

4. Makes Database More Efficient

Queries run faster because the database becomes structured and optimized.

# Relational database
- Relational database le euta table batw arko table ma relation dekauxa.

A Relational Database (RDBMS) is a type of database where:

- Data is stored in tables (relations)

- Each table contains rows (records) and columns (attributes)

- Tables are connected using keys:

1) Primary Key – uniquely identifies each row

2) Foreign Key – links one table to another

Examples of RDBMS:

MySQL

PostgreSQL

Oracle

SQL Server

## Key Features of a Relational Database

1) Data stored in tables

2) Relationships between tables (1-to-1, 1-to-many, many-to-many)

3) Supports SQL for querying data

4) Ensures data integrity using constraints

### Note= A Relational Database (RDBMS) stores data in multiple related tables using primary keys and foreign keys. Normalization is the process that organizes these tables properly so the database works efficiently.

In other words:

- Relational database = system of storing data in related tables

- Normalization = rules to design those tables correctly


## jun sukai relational database ko connection ni django ko ORM le handle garxa

# What is a Django Model?
- A Django Model is a Python class that represents a database table.

```python
from django.db import models

class Student(models.Model):
    first_name = models.CharField(max_length=100)
    age = models.IntegerField()
```

Django creates a tables like:
```python
student
-------------------------
id | first_name | age
```

# Types of Relationships in Django:
Django supports:-
![relationship_in_django](image.png)

## Note= Many to one is mostly used. One to One and Many to Many are rarely used.

1) One to many (Foreign Key) or Many to One
- mostly used

Scenario= A department has many students. (Many students can enroll in one department)

## Model
```python
class Department(models.Model):
    name = models.CharField(max_length=100)

class Student(models.Model):
    first_name = models.CharField(max_length=100)
    department = models.ForeignKey(Department, on_delete=models.CASCADE)
```

### Cascade ma euta delete bhaye tyo snga related ni hatxa, parent lai delete garda tesko child ni delete hunxa bhane

* On_delete= models.CASCADE alternatives:-

1) Models.Protected
- aba tyo department delete garna mildaina, protected error aauxa

2) Models.RESTRICT
- restricted error dinxa

3) Models.SET_NULL
- mostly used
- parenet delete bayeni, child delete bayena. esle relation hataidinxa.

## Database Tables
```python
department: id | name
student:    id | first_name | department_id
```

## Query Examples
```python
student.department.name            # Student → Department
department.student_set.all()       # Department → Students
```

2) One to One Relationship
- Used when one model extends another.

## Example
```python
class Profile(models.Model):
    student = models.OneToOneField(Student, on_delete=models.CASCADE)
    bio = models.TextField()
```

## Queries
```python
student.profile.bio
profile.student.first_name
```

3) Many to Many Relationship
Scenario= A Student can join many COurses and a Course can have many Students.

## Model
```python
class Course(models.Model):
    name = models.CharField(max_length=100)

class Student(models.Model):
    first_name = models.CharField(max_length=100)
    courses = models.ManyToManyField(Course)
```

## Behind the Scenes 
Django creates a join table:
```python
student_courses
-------------------------
id | student_id | course_id
```

## Queries
```python
student.courses.add(course)
student.courses.all()
course.student_set.all()
```

# Best practices for Django Models:
- harek changes pachi makemigrations ra migrate garni.
- migrations file are dependent so first ko delete garna hudaina.
