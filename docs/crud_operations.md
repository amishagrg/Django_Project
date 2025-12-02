# CRUD Operations
CRUD stands for:-
- C= Create (add new data)
- R= Retrieve (read/view data)
- U= Update (edit existing data)
- D= Delete (remove data)
### Every web application uses CRUD operations to interact with the database.

### Data ma kam garna CRUD operations are needed.

### Django makes CRUD very easy with its ORM, Forms and Views.

## CRUD operations are performed using Http methods in wep applications.
1) To Create, the browser sends a POST request
2) To Retrieve, it sends a GET request
3) To Update, it ssends a PUT request
4) To Delete, it sends a DELETE request
So the HTTP method tells the server what kind of CRUD action the user wants to perform.

### CRUD= database actions
### Http methods= browser to server communication actions

## Example:-
User clicks "Submit" = Browser sends POST
Django receives POST = Executes CREATE in database


# Http methods in Django
- An http method tells the server what action the client wants to perform.
- Most used http methods in Django are:-
1) Post
2) PUT (Update)
3) Delete
4) GET (Retrieve)

1) post baneko kai kura database ma patauni. (postman le chitthi pataye jhai post le kai kura database ma patauxa)

## Django Forms

### A form is needed for post because data insert garera patauna lai form huna parxa. 

A form provides the input fields where the user types the data that will be sent with POST. Without a form, the browser has nothing to send.

## Context in Django
- Context bhaneko dictionary ho ani frotend ma dekaune kura context ma pataune ho.

- Context= Data passed from views.py to HTML templates.

### Example
In views.py:
```python
x = 10
```

In template:
```python
{{ x }}
```
### it won't work because the template cannot see x unless we send it through context
So, in views .py:
```python
def sample_view(request):
    x = 10
    return render(request, "page.html", {"x": x})
```
Now, it will work

## How data flows in Django when a user fills a form ( Back to Django Form)
![Django-form](Form-flow-django.jpeg)

### Explanation of the above diagram:-
First, the user sees an HTML template with a form and enters some information. When they submit the form, the data is sent to the Django view, which receives and processes the input. The view then interacts with the model to either save the data into the database or retrieve data from it. Once the view finishes working with the database, it sends the final data back to another template using context. The template displays the result to the user. In simple terms, the flow is: User → Template/Form → View → Model/Database → View → Template → User.

### Note= user le directly views snga interact garna mildaina, template batw garxa.

## There are two types of forms in Django
1) Forms (Normal Form)
- We define fields manually.
```python
from django import forms

class ContactForm(forms.Form):
    name = forms.CharField(max_length=100)
    email = forms.EmailField()
    message = forms.CharField(widget=forms.Textarea)
```

2) ModelForms (Form linked with a database model)
- Model ma bayeko kura matra create garna model form use garna milxa.

- ModelForm is used to automatically create form fields based on the fields defined in your model.

- Django creates the form fields from your model.

```
from django import forms
from .models import Student

class StudentForm(forms.ModelForm):
    class Meta:
        model = Student
        fields = ['name', 'email', 'age']
```

### How Django Forms Work (Simple Flow)
- User opens a page → sees the form
- User fills the form → clicks "Submit"
- The browser sends a POST request
- Django receives the POST data
- The form checks if data is valid
- If valid → save to database / process
- If invalid → show errors to user

### Difference between normal form and model form:-
- A normal form is only responsible for collecting input from the user. No validation, not connected to the database, cannot save data.
- A model form comes with built-in validation, prevents hackers(CSRF protection), automatically creates Html input fields and works with database using ModelForm as ModelForm can automatically save data. Example:-
```python
form.save()
```

## Example of post request:-
In views.py:-
```python
def student_create(request):
    if request.method == "POST":
        form = StudentForm(request.POST)
        if form.is_valid():
            form.save()   # creates new row in DB
            return HttpResponse("Student created successfully!")
```
Expalnation= When the user fills the form and clicks the Save button, the browser sends a POST request to the same view. POST means the user is sending data to the server. In the view, Django reads the data from request.POST and puts it inside the StudentForm. Then Django checks if the form is valid. If everything is correct, the form.save() method automatically creates a new Student record in the database. Finally, Django returns a success message. This step represents the Create operation from CRUD.

### CSRF Token (Important for POST)
Django requires {% csrf_token %} to protect from attacks.

Without it, Django will block your POST request.

2) Update (Put)
- kai existing kura modify,edit garna update is used.

## Example (Edit student with ID= 3)
In views.py:
```python
def student_update(request, id):
    student = Student.objects.get(id=id)

    if request.method == "GET":
        form = StudentForm(instance=student)
        return render(request, "update.html", {"form": form})

    if request.method == "POST":
        form = StudentForm(request.POST, instance=student)
        if form.is_valid():
            form.save()   # updates existing record
            return HttpResponse("Student updated successfully!")
```
Explanation= Updating follows two steps.
First, when the user clicks an “Edit” button, they reach a page where Django retrieves the existing student record from the database using its ID. Django then loads this data into the form by passing instance=student to the ModelForm. This displays a form that is already filled with the old values. This happens on a GET request.

When the user edits the information and clicks “Update,” the browser sends a POST request again. This time, Django creates the form using both the new data and the old instance. After validation, form.save() updates the existing student record instead of creating a new one. This is the Update operation in CRUD.

3) Delete
- kai kura remove garna from the database.
## Example
In views.py:
```python
def student_delete(request, id):
    student = Student.objects.get(id=id)

    if request.method == "GET":
        return render(request, "delete.html", {"student": student})

    if request.method == "POST":
        student.delete()   # removes record
        return HttpResponse("Student deleted successfully!")
```
Expalnation= When the user chooses to delete a record, Django first shows a confirmation page using a GET request. This ensures the user does not delete something by accident. The user then clicks the “Delete” button, which sends a POST request. Django receives this POST request, fetches the student object from the database, and calls student.delete(). This removes the record permanently from the database. Django then sends a message saying the student was deleted. This represents the Delete operation in CRUD.

4) Retrieve (Get)
- to show something, student ko detail chaiye student lai retrieve garne.
## Example:
In views.py
```python
def student_create(request):
    if request.method == "GET":
        form = StudentForm()   # empty form
        return render(request, "create.html", {"form": form})
```

In index.html:
```python
<form method="POST">
    {% csrf_token %}
    {{ form.as_p }}
    <button type="submit">Save</button>
</form>
```
Explanation= When the user first opens the page to add a student, the browser automatically sends a GET request to the server. In the view, Django checks if the request method is GET, and if it is, it creates an empty StudentForm() using the ModelForm. This form contains input fields for all the model fields (name and age). The server then sends this form to the HTML template, and the template displays it using {{ form.as_p }}. At this stage, no data is sent or saved—Django is only retrieving the form and showing it to the user.

# Note= kunai method define garechaina bhane that is get method.
