from django.shortcuts import get_object_or_404, redirect, render

from accounts.permissions import role_required

from .forms import EmployeeForm,DepartmentForm,DesignationForm
from .models import Department, Designation, Employee
from django.core.paginator import Paginator
from django.core.exceptions import PermissionDenied
from django.http import JsonResponse


@role_required("HR_ADMIN")
def employee_list(request):

    employees = Employee.objects.all()

    search = request.GET.get("search", "").strip()
    department = request.GET.get("department", "")
    designation = request.GET.get("designation", "")
    status = request.GET.get("status", "")

    if search:
        employees = employees.filter(
            employee_id__icontains=search
        ) | employees.filter(
            first_name__icontains=search
        ) | employees.filter(
            last_name__icontains=search
        ) | employees.filter(
            email__icontains=search
        )

    if department:
        employees = employees.filter(
            department_id=department
        )

    if designation:
        employees = employees.filter(
            designation_id=designation
        )

    if status:
        employees = employees.filter(
            status=status
        )

    # Pagination
    paginator = Paginator(employees, 10)

    page_number = request.GET.get("page")

    page_obj = paginator.get_page(page_number)

    context = {
        "employees": page_obj,
        "page_obj": page_obj,
        "departments": Department.objects.all(),
        "designations": Designation.objects.all(),
        "search": search,
        "department": department,
        "designation": designation,
        "status": status,
    }

    return render(
        request,
        "employees/employee_list.html",
        context,
    )

@role_required("HR_ADMIN")
def employee_create(request):

    if request.method == "POST":

        form = EmployeeForm(request.POST)

        if form.is_valid():
            form.save()

            return redirect("employee_list")

    else:

        form = EmployeeForm()

    context = {
        "form": form,
    }

    return render(
        request,
        "employees/employee_form.html",
        context,
    )

@role_required("HR_ADMIN", "MANAGER", "EMPLOYEE")
def employee_detail(request, pk):

    employee = get_object_or_404(
        Employee,
        pk=pk,
    )

    user = request.user

    if user.is_superuser:
        pass

    elif user.role == "HR_ADMIN":
        pass

    elif user.role == "MANAGER":

        employee_profile = user.employee_profile

        if employee.manager != employee_profile:
            raise PermissionDenied

    elif user.role == "EMPLOYEE":

        employee_profile = user.employee_profile

        if employee.pk != employee_profile.pk:
            raise PermissionDenied

    else:
        raise PermissionDenied

    context = {
        "employee": employee,
    }

    return render(
        request,
        "employees/employee_detail.html",
        context,
    )
@role_required("HR_ADMIN")
def employee_update(request, pk):

    employee = get_object_or_404(
        Employee,
        pk=pk,
    )

    if request.method == "POST":

        form = EmployeeForm(
            request.POST,
            instance=employee,
        )

        if form.is_valid():

            form.save()

            return redirect(
                "employee_detail",
                pk=employee.pk,
            )

    else:

        form = EmployeeForm(
            instance=employee,
        )

    context = {
        "form": form,
        "employee": employee,
    }

    return render(
        request,
        "employees/employee_form.html",
        context,
    )
@role_required("HR_ADMIN")
def employee_deactivate(request, pk):

    employee = get_object_or_404(
        Employee,
        pk=pk,
    )

    if request.method == "POST":

        employee.status = Employee.Status.INACTIVE
        employee.save()

        return redirect(
            "employee_detail",
            pk=employee.pk,
        )

    context = {
        "employee": employee,
    }

    return render(
        request,
        "employees/employee_confirm_deactivate.html",
        context,
    )
@role_required("HR_ADMIN")
def employee_list(request):

    employees = Employee.objects.all()

    search = request.GET.get("search", "").strip()
    department = request.GET.get("department", "")
    designation = request.GET.get("designation", "")
    status = request.GET.get("status", "")

    if search:
        employees = employees.filter(
            employee_id__icontains=search
        ) | employees.filter(
            first_name__icontains=search
        ) | employees.filter(
            last_name__icontains=search
        ) | employees.filter(
            email__icontains=search
        )

    if department:
        employees = employees.filter(
            department_id=department
        )

    if designation:
        employees = employees.filter(
            designation_id=designation
        )

    if status:
        employees = employees.filter(
            status=status
        )

    context = {
        "employees": employees,
        "departments": Department.objects.all(),
        "designations": Designation.objects.all(),
        "search": search,
        "department": department,
        "designation": designation,
        "status": status,
    }

    return render(
        request,
        "employees/employee_list.html",
        context,
    )
@role_required("HR_ADMIN", "MANAGER", "EMPLOYEE")
def employee_list(request):

    if request.user.is_superuser:
        employees = Employee.objects.all()

    elif request.user.role == "HR_ADMIN":
        employees = Employee.objects.all()

    elif request.user.role == "MANAGER":

        employee_profile = request.user.employee_profile

        employees = Employee.objects.filter(
            manager=employee_profile
        )

    elif request.user.role == "EMPLOYEE":

        employee_profile = request.user.employee_profile

        employees = Employee.objects.filter(
            pk=employee_profile.pk
        )

    else:
        employees = Employee.objects.none()

    search = request.GET.get("search", "").strip()
    department = request.GET.get("department", "")
    designation = request.GET.get("designation", "")
    status = request.GET.get("status", "")

    if search:
        employees = employees.filter(
            employee_id__icontains=search
        ) | employees.filter(
            first_name__icontains=search
        ) | employees.filter(
            last_name__icontains=search
        ) | employees.filter(
            email__icontains=search
        )

    if department:
        employees = employees.filter(
            department_id=department
        )

    if designation:
        employees = employees.filter(
            designation_id=designation
        )

    if status:
        employees = employees.filter(
            status=status
        )

    paginator = Paginator(employees, 10)

    page_number = request.GET.get("page")

    page_obj = paginator.get_page(page_number)

    context = {
        "employees": page_obj,
        "page_obj": page_obj,
        "departments": Department.objects.all(),
        "designations": Designation.objects.all(),
        "search": search,
        "department": department,
        "designation": designation,
        "status": status,
    }

    return render(
        request,
        "employees/employee_list.html",
        context,
    )
@role_required("HR_ADMIN")
def department_list(request):

    departments = Department.objects.all()

    context = {
        "departments": departments,
    }

    return render(
        request,
        "employees/department_list.html",
        context,
    )
@role_required("HR_ADMIN")
def department_create(request):

    if request.method == "POST":

        form = DepartmentForm(request.POST)

        if form.is_valid():

            form.save()

            return redirect("department_list")

    else:

        form = DepartmentForm()

    context = {
        "form": form,
    }

    return render(
        request,
        "employees/department_form.html",
        context,
    )
@role_required("HR_ADMIN")
def department_delete(request, pk):

    department = get_object_or_404(
        Department,
        pk=pk,
    )

    if request.method == "POST":

        department.delete()

        return redirect(
            "department_list"
        )

    context = {
        "department": department,
    }

    return render(
        request,
        "employees/department_confirm_delete.html",
        context,
    )
@role_required("HR_ADMIN")
def department_update(request, pk):

    department = get_object_or_404(
        Department,
        pk=pk,
    )

    if request.method == "POST":

        form = DepartmentForm(
            request.POST,
            instance=department,
        )

        if form.is_valid():

            form.save()

            return redirect(
                "department_list"
            )

    else:

        form = DepartmentForm(
            instance=department,
        )

    context = {
        "form": form,
        "department": department,
    }

    return render(
        request,
        "employees/department_form.html",
        context,
    )
@role_required("HR_ADMIN")
def designation_list(request):

    designations = Designation.objects.all()

    context = {
        "designations": designations,
    }

    return render(
        request,
        "employees/designation_list.html",
        context,
    )
@role_required("HR_ADMIN")
def designation_create(request):

    if request.method == "POST":

        form = DesignationForm(request.POST)

        if form.is_valid():

            form.save()

            return redirect("designation_list")

    else:

        form = DesignationForm()

    context = {
        "form": form,
    }

    return render(
        request,
        "employees/designation_form.html",
        context,
    )
@role_required("HR_ADMIN")
def designation_update(request, pk):

    designation = get_object_or_404(
        Designation,
        pk=pk,
    )

    if request.method == "POST":

        form = DesignationForm(
            request.POST,
            instance=designation,
        )

        if form.is_valid():

            form.save()

            return redirect(
                "designation_list"
            )

    else:

        form = DesignationForm(
            instance=designation,
        )

    context = {
        "form": form,
        "designation": designation,
    }

    return render(
        request,
        "employees/designation_form.html",
        context,
    )
@role_required("HR_ADMIN")
def designation_delete(request, pk):

    designation = get_object_or_404(
        Designation,
        pk=pk,
    )

    if request.method == "POST":

        designation.delete()

        return redirect(
            "designation_list"
        )

    context = {
        "designation": designation,
    }

    return render(
        request,
        "employees/designation_confirm_delete.html",
        context,
    )
@role_required("HR_ADMIN", "MANAGER", "EMPLOYEE")
def designation_by_department(request):

    department_id = request.GET.get("department_id")

    designations = Designation.objects.filter(
        department_id=department_id
    ).values(
        "id",
        "name",
    )

    return JsonResponse(
        list(designations),
        safe=False,
    )