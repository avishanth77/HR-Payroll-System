from django.contrib.auth.decorators import login_required
from django.db.models import Count
from django.shortcuts import render

from employees.models import Employee


@login_required
def dashboard(request):

    user = request.user

    if user.is_superuser or user.role == "HR_ADMIN":

        total_employees = Employee.objects.count()

        active_employees = Employee.objects.filter(
            status=Employee.Status.ACTIVE
        ).count()

        inactive_employees = Employee.objects.filter(
            status=Employee.Status.INACTIVE
        ).count()

        context = {
            "dashboard_type": "HR_ADMIN",
            "total_employees": total_employees,
            "active_employees": active_employees,
            "inactive_employees": inactive_employees,
        }

        return render(
            request,
            "dashboard/hr_dashboard.html",
            context,
        )

    elif user.role == "MANAGER":

        employee_profile = user.employee_profile

        team_members = Employee.objects.filter(
            manager=employee_profile
        )

        team_count = team_members.count()

        active_team_count = team_members.filter(
            status=Employee.Status.ACTIVE
        ).count()

        context = {
            "dashboard_type": "MANAGER",
            "team_count": team_count,
            "active_team_count": active_team_count,
        }

        return render(
            request,
            "dashboard/manager_dashboard.html",
            context,
        )

    elif user.role == "EMPLOYEE":

        employee_profile = user.employee_profile

        context = {
            "dashboard_type": "EMPLOYEE",
            "employee": employee_profile,
        }

        return render(
            request,
            "dashboard/employee_dashboard.html",
            context,
        )

    else:

        return render(
            request,
            "dashboard/dashboard.html",
        )