from django.shortcuts import render, redirect
from .models import Student

# Create your views here.
from .forms import StudentModelForm, UpdateStudentModelForm
from django.contrib.auth.decorators import login_required


@login_required
def list_students(request):
    students = Student.objects.all()
    context = {"students": students}
    return render(request, "app1/list.html", context)


def create(request):
    # Handeling Post method and creating a student
    if request.method == "POST":
        form = StudentModelForm(request.POST)
        if form.is_valid():
            form.save()
        else:
            print(form.errors)

    context = {
        "form": StudentModelForm(),
    }
    return render(request, "app1/index.html", context)


def about(request):
    return render(request, "app1/about.html")


def update_student(request, id):
    student = Student.objects.get(id=id)
    if request.method == "POST":
        # pass data to the form
        form = UpdateStudentModelForm(request.POST, instance=student)
        if form.is_valid():
            form.save()
            return redirect("list_students")
        else:
            form = UpdateStudentModelForm(instance=student)
    context = {
        "form": UpdateStudentModelForm(instance=student),
    }
    return render(request, "app1/index.html", context)


def delete_student(request, id):
    student = Student.objects.get(id=id)
    student.delete()
    return redirect("list_students")


def retrive_student(request, id):
    student = Student.objects.get(id=id)

    return render(request, "app1/student.html", {"student": student})


"""     students = Student.objects.all()
    context = {"students": students}
    return render(request, "app1/list.html", context) """