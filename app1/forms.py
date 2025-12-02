from django import forms
from .models import Student


""" class StudentForm(forms.Form):
    first_name = forms.CharField(max_length=30, label="First Name")
    last_name = forms.CharField(max_length=30, label="Last Name")
    age = forms.IntegerField(required=False, label="Age") """


class StudentModelForm(forms.ModelForm):
    class Meta:
        model = Student
        fields = "__all__"


class UpdateStudentModelForm(forms.ModelForm):
    class Meta:
        model = Student
        fields = ["department"]