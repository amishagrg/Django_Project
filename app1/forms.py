from django import forms
from .models import Student


""" class StudentForm(forms.Form):
    first_name = forms.CharField(max_length=30, label="First Name")
    last_name = forms.CharField(max_length=30, label="Last Name")
    age = forms.IntegerField(required=False, label="Age") """


class StudentModelForm(forms.ModelForm):
    class Meta:
        model = Student
        exclude = ["created_at", "created_by"]

    def __init__(self, *args, **kwargs):
        super(StudentModelForm, self).__init__(*args, **kwargs)
        for field in self.fields:
            self.fields[field].widget.attrs.update(
                {"class": "form-control", "placeholder": f"Enter {field}"}
            )


class UpdateStudentModelForm(forms.ModelForm):
    class Meta:
        model = Student
        fields = ["department"]

    def __init__(self, *args, **kwargs):
        super(UpdateStudentModelForm, self).__init__(*args, **kwargs)
        for field in self.fields:
            self.fields[field].widget.attrs.update(
                {"class": "form-control", "placeholder": f"Enter {field}"}
            )