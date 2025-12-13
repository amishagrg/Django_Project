# Table of Contents
1) Django Introduction

2) Virtual Environment
-  Django Admin Panel
- ORM

3) Template 
- Jinja Template
- Template Inheritance
- URL handling

4) CRUD operations

5) Relational database

6) Django Authentication
- Session
- Cookies

7) Static & Static files

8) Signals

9) Permissions & Middlewares

10) DRF
- API


# Django

Django bhaneko python- based framework ho which helps to makes web applications. 

## Why django?
- python ko popularity cha ani familiarity with python.
- Django provides built-in authentication so, we do not need to create your own login, logout, password system from zero.
- Django provides built-in password hashing. 
### Password hashing means converting a password into a fixed-length, unreadable string so that if someone hacks the database, they should not see real passwords.
- Django has large community.
- Django comes with admin panel that is django creates a full admin dashboard automatically to manage your data.
- Django chai highest star framework ho.
- Django is scalable.

## Now what is web app and difference between website and webapp?
Ans= Websites are static whereas webapp are dynamic.

## Webserver
kunai pani webapp chalna lai webserver chainxa. Webserver le webapp lai browser ma render garne kaam garxa. 
- Webserver lai suru gareko = python manage.py runserver

## Http request
- Http request uses http protocol (Hyper text transfer protocol)

When we type

```
https://google.com
```

Our browser sends an Http request:
- “Server, give me the homepage of google.com.”

Then, the server responds:
- “Here is the homepage HTML.”

## Hyper text transfer protocol (Http)
- Http is a set of rules that our browser uses to request and receive webpages from server.
- Http is a Stateless protocol that is every http request is treated as a completely new and seperate request.
The server does not remember anything about previous requests.

Example:- 
Request 1:

Browser → “Give me the homepage.”

Request 2:

Browser → “Give me the login page.”

Request 3:

Browser → “Show my cart.”

The server treats all three like new requests from an unknown user.

It does not automatically remember:

- who you are

- whether you logged in

- what items are in your cart

## Stateless and stateful
- A stateless system does NOT remember anything about previous requests or interactions. Http is Stateless
- A stateful system remembers previous interactions. The database connection is stateful as db open, kai kura insert and database close garyo:- euta kam pachi arko kam huna paryo, agadi k kura bayo tyo track garna parxa db le so, db ma hune connection is stateful.

## WSGI (Web server gateway interface)
- Webbrowser ma render hune kura is html so, python ko kura html ma kasari dekaune kam wsgi le garxa.
- Sabai http request lai handle garne kaam wsgi le garxa

### Render means to produce or display something on the screen.

## static vs dynamic
- Static means fixed, Does not change automatically and the content or behaviour remains the same until someone manually updates it. 
Static website does not interact with database.

- Dynamic means changes automatically and the content or behaviour changes.
Dynamic web apps interacts with database.

## MVT (Model, View, Template) Architecture
1) Model= It is the part that handles the database.

What it does?
- Defines the structure of our data.
- Creates database tables.
- Interacts with the database (CRUD)

2) View= The view contains the logic of our application.

What it does?
- Takes a request from the user.
- Fetches data from the model.
- Sends data to the template.

3) Template= The template is the Html page that the user sees.

What it does?
- Displays data
- Contains html + Django template language

### How MVT works? (Flow)
1) User enters a URL.
The user types something like:
```
www.mywebsite.com/students
```
This request goes to Django.

2) URL goes to a View.
Django checks the urls.py file to see which view function should handle this URL.

Example in urls.py:
``` python
path('students/', views.show_students)
```
This means: If someone visits /students, run the show_students function from views

3) The view interacts with the model to access or update the database.

4) After the View receives data from the database, it sends that data to an HTML file (Template) to display it.
 
5) The Template shows the final HTML to the user

### Simple Example to Explain MVT

Imagine a page that shows a list of students.

Model → defines Student table
View → collects students from database
Template → displays the students on web page



