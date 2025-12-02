from django.urls import path
from .views import (
    create,
    about,
    list_students,
    update_student,
    delete_student,
    retrive_student,
)

urlpatterns = [
    path("", create),
    path("about/", about, name="about"),
    path("students/", list_students, name="list_students"),
    path("student/<int:id>", update_student, name="update_student"),
    path("student/delete/<int:id>", delete_student, name="delete_student"),
    path("student/view/<int:id>", retrive_student, name="retrive_student"),
]