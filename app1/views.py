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


@login_required
def create(request):
    # Handeling Post method and creating a student
    if request.method == "POST":
        created_by_user = request.user
        form = StudentModelForm(request.POST)
        if form.is_valid():
            student = form.save(commit=False)
            student.created_by = created_by_user
            student.save()
            return redirect("list_students")
        else:
            print(form.errors)

    context = {
        "form": StudentModelForm(),
    }
    return render(request, "app1/index.html", context)


def about(request):
    return render(request, "app1/about.html")


@login_required
def update_student(request, id):
    student = Student.objects.get(id=id)
    if request.method == "POST":
        # pass data to the form
        if request.user == student.created_by:
            form = UpdateStudentModelForm(request.POST, instance=student)

            if form.is_valid():
                form.save()
                return redirect("list_students")
            else:
                form = UpdateStudentModelForm(instance=student)
        else:
            return render(
                request,
                "app1/error.html",
                {"message": "You do not have permission to update this student."},
            )
    context = {}
    context["form"] = UpdateStudentModelForm(instance=student)
    return render(request, "app1/index.html", context)


# creating permission so that only user who created the student can delete it
@login_required
def delete_student(request, id):
    student = Student.objects.get(id=id)
    if request.user == student.created_by:
        student.delete()
        return redirect("list_students")
    else:
        return render(
            request,
            "app1/error.html",
            {"message": "You do not have permission to delete this student."},
        )


def retrive_student(request, id):
    student = Student.objects.get(id=id)

    return render(request, "app1/student.html", {"student": student})


"""     students = Student.objects.all()
    context = {"students": students}
    return render(request, "app1/list.html", context) """