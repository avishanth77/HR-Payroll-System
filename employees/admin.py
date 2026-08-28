from django.contrib import admin

from .models import Department, Designation, Employee


@admin.register(Department)
class DepartmentAdmin(admin.ModelAdmin):
    list_display = ("id", "name", "description")
    search_fields = ("name",)


@admin.register(Designation)
class DesignationAdmin(admin.ModelAdmin):
    list_display = ("id", "name", "description")
    search_fields = ("name",)



@admin.register(Employee)
class EmployeeAdmin(admin.ModelAdmin):

    list_display = (
        "employee_id",
        "first_name",
        "last_name",
        "email",
        "user",
        "department",
        "designation",
        "manager",
        "status",
    )

    list_filter = (
        "department",
        "designation",
        "status",
        "employment_type",
    )

    search_fields = (
        "employee_id",
        "first_name",
        "last_name",
        "email",
    )