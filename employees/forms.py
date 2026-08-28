from django import forms

from .models import Department, Designation, Employee


class EmployeeForm(forms.ModelForm):
    def __init__(self, *args, **kwargs):

        super().__init__(*args, **kwargs)

        self.fields["manager"].queryset = Employee.objects.filter(
            user__role="MANAGER"
        )

    class Meta:
        model = Employee

        fields = [
            "user",
            "employee_id",
            "first_name",
            "last_name",
            "email",
            "phone",
            "date_of_birth",
            "gender",
            "address",
            "date_of_joining",
            "department",
            "designation",
            "manager",
            "employment_type",
            "status",
            "bank_account_number",
            "bank_ifsc",
            "emergency_contact_name",
            "emergency_contact_phone",
        ]
        def clean(self):

            cleaned_data = super().clean()

            department = cleaned_data.get("department")
            designation = cleaned_data.get("designation")
            manager = cleaned_data.get("manager")

            if (
                department
                    and designation
                    and designation.department_id != department.id
                ):

                raise forms.ValidationError(
                         "The selected designation does not belong to the selected department."
                                )

            if self.instance.pk and manager:

                    if manager.pk == self.instance.pk:

                        raise forms.ValidationError(
                "An employee cannot be their own manager."
            )

            return cleaned_data
        def clean_email(self):

            email = self.cleaned_data.get("email")

            if email:
                email = email.lower().strip()

            return email

class DepartmentForm(forms.ModelForm):

    class Meta:
        model = Department

        fields = [
            "name",
            "description",
        ]

class DesignationForm(forms.ModelForm):

    class Meta:
        model = Designation

        fields = [
            "department",
            "name",
            "description",
        ]

