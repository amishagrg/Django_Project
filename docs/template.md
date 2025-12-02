# Jinja tempalte
- Jinja template is a template engine used to write dynamic HTML pages.
- It allows us to insert Python code inside HTML so our webpage can display data, loop through items, show conditions, etc.
- A Jinja template is an HTML file that contains special tags like:
1) {{ ... }} → to show values of the variable
2) {% ... %} → to write logic (loops, conditions) and we need to end for loop  as well and there should not be anyu space between % and curly braces.

## Why use Jinja templates?
Because pure HTML cannot:

- Display data from a database

- Loop through items (like a list of products)

- Show conditional content (if/else)

- Reuse components like headers/footers

Jinja adds these abilities to HTML.


## Template Inheritance (extend)
- Template Inheritance is the concept of having a parent template(base.html) and child templates reuse it. sabai lai chaini kura ekai thau ma rakexa bhane i.e. base.html.

Note= every page le base lai extend garxa kina ki base ma every page lai chaini content hunxa.

- The tag used to implement template inheritance is extends.

- Example:
```python
{% extends "base.html" %}
```
Note= extends ek thau ma amtra use garna milxa at line 1.

- ek thau ma bhako kura arko thau ma use garna payo so, inheritance.

- It helps us to avoid repeating the same Html code.

- Template inheritance means:

Create one main template and then, reuse it in all pages.

Example:

1) header

2) navbar

3) footer

4) common CSS
These stay the same on every page.

We put them once in a base.html file.

Then each page (home, about, contact, etc.) can use this base and only change the middle content.

### Example
1) Create a Base Template (base.html)

```python
<!DOCTYPE html>
<html>
<head>
    <title>My Website</title>
</head>
<body>

    <nav>
        <!-- navbar code -->
    </nav>

    {% block content %}
    {% endblock %}

    <footer>
        <!-- footer code -->
    </footer>

</body>
</html>
```
#### {% block body %}
#### {% endblock body %}
In base.html, yo bitra change hune kura jastai home page ko content, about page ko content aauxa.

2) Child Template Extends the Base (home.html)

```python
{% extends "base.html" %}

{% block content %}
<h1>Welcome to the Home Page</h1>
<p>This is home page content.</p>
{% endblock %}
```

### How it works?
- Django loads home.html

- It sees {% extends "base.html" %}

- It inserts the home page’s content into the {% block body %} area inside base.html

- The final HTML shown to the user contains:

1) navbar

2) footer

3) home page content

### Why Template Inheritance is Important?
- Avoid repeating navbar, header, footer in every page
- Makes code clean and manageable
- Encourages DRY (Don’t Repeat Yourself) principle

Note= euta page ma euta banda badi extend garna mildaina

## include
- extends is a part of template inheritance but include is not template inheritance, its a seperate feature.
- include is used when we want to reuse small parts of Html in multiple pages.
- include le certain thau ma chaine ra ceratin thau ma na chaine kura segregate garxa.
- Example: aba kunai kunai pages ma matra nav bar chaiyo ani kunai pages ma nav bar chaiyena jastai:-
1) Pages with navbar: Home, Dashboard, About, Profile
2) Pages without navbar: Login, Register, Password Reset

❌ Why You Should NOT Put Navbar Directly in base.html
If we put the navbar inside base.html, like this:

```python
<body>
    <nav> ... </nav>   <!-- inside base -->
    {% block body %}{% endblock %}
</body>
```
### Then every single page that extends base.html will automatically get the navbar.

This becomes a problem when:

- You want login page to have no navbar

- You want register page to have no navbar

✔ The Solution: Use a Separate nav.html and Include It Only Where Needed

Instead of putting navbar inside base.html… we create a seperate nav.html file which only contains out navbar code.

### Then, on pages where we want navbar we can do

```python
{% include "nav.html" %}
```
### And on pages where we don’t want it, we simply do not include it.

❓ If extending base.html always gives navbar, then can’t we just avoid extending base.html on pages that don't need navbar?

Ans= No, beacause our base.html contains:-
- <html>…</html>

- <head> section

- CSS links (Bootstrap, styles)

- JS scripts

- Reusable layout

- Common blocks ({% block body %})

### If we do not extend base.html, that page loses:
❌ Bootstrap
❌ CSS
❌ JavaScript
❌ global style
❌ common layout
❌ header/footer structure
❌ consistent look
❌ mobile responsiveness
❌ meta tags
❌ titles

- This is why EVERY page MUST extend base.html.

## URL handling
- django ko jinja template bitra url cha.
- Recommended= bahira double inverted comma ani bitra single inverted comma use garni.

- Example:-
###  In urls.py
```python
path('about/', views.about, name='about'),
```
### Note= This name should be unique.

### In tempalte(Html)
When we write this in a template:-
```python
<a href="{% url 'about' %}">About</a>
```
1) It sees the URL name 'about'.

2) It goes to urls.py, finds the path with name='about'.

3) It takes the real URL (example: /about/) and replaces the tag.

4) The browser finally receives:
```python
<a href="/about/">About</a>
```
5) When the user clicks it, the browser goes to /about/, and Django shows the About page.

So in short:
{% url 'about' %} gets converted into the real link and takes the user to the correct page.

### In django= {% url 'route_name' %}


### When do you use {% url %} inside templates?

navbar links

buttons

redirects

profile pages

product pages

edit/delete pages
### Basically, anywhere we need a link.

### If we hardcode URL:

❌ You must update many templates if someone changes the URL
❌ Links break if someone changes the URL

If we use {% url %}:

✔️ We never change templates
✔️ URLs update automatically
✔️ Website never breaks


⭐ Imagining a real situation
You write this in your template:
<a href="/about/">About</a>


This means:
➡️ “Go to the page whose URL is /about/”

Now later, is someone changes the URL in urls.py:
path('about-us/', views.about, name='about')


So now the real URL is:

/about-us/


But your template is still using:

/about/


❌ That URL does not exist anymore
❌ Clicking the link will give 404 – page not found
❌ You must manually fix every template that used /about/

⭐ What happens if you use {% url 'about' %} instead?

You write:

<a href="{% url 'about' %}">About</a>


In urls.py:

path('about/', views.about, name='about')


Django converts the tag to:

/about/

Now the teacher changes the URL to:
path('about-us/', views.about, name='about')


But the name is still the same: 'about'

So Django automatically converts the tag to:

/about-us/


➡️ You do NOT change anything in your template
➡️ Templates never break