from django.urls import path

from .views import (
    department_create,
    department_delete,
    department_list,
    department_update,
    designation_by_department,
    designation_create,
    designation_delete,
    designation_list,
    designation_update,
    employee_create,
    employee_deactivate,
    employee_detail,
    employee_list,
    employee_update,
)

urlpatterns = [
    path(
        "",
        employee_list,
        name="employee_list",
    ),

    path(
        "add/",
        employee_create,
        name="employee_create",
    ),

    path(
        "<int:pk>/",
        employee_detail,
        name="employee_detail",
    ),

    path(
        "<int:pk>/edit/",
        employee_update,
        name="employee_update",
    ),
    path(
        "<int:pk>/deactivate/",
        employee_deactivate,
        name="employee_deactivate",
    ),
    path(
    "departments/",
    department_list,
    name="department_list",
),

path(
    "departments/add/",
    department_create,
    name="department_create",
),

path(
    "departments/<int:pk>/edit/",
    department_update,
    name="department_update",
),

path(
    "departments/<int:pk>/delete/",
    department_delete,
    name="department_delete",
),

path(
    "designations/",
    designation_list,
    name="designation_list",
),

path(
    "designations/add/",
    designation_create,
    name="designation_create",
),

path(
    "designations/<int:pk>/edit/",
    designation_update,
    name="designation_update",
),

path(
    "designations/<int:pk>/delete/",
    designation_delete,
    name="designation_delete",
),
path(
    "designations/by-department/",
    designation_by_department,
    name="designation_by_department",
),
]