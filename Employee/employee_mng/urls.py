from django.urls import path
from .views import (
    employee_list,
    employee_create,
    employee_detail,
    employee_update,
    employee_delete,
)

urlpatterns = [
    path("", employee_list, name="employee_list"),
    path("add/", employee_create, name="employee_add"),
    path("<int:emp_id>/", employee_detail, name="employee_detail"),
    path("<int:emp_id>/edit/", employee_update, name="employee_edit"),
    path("<int:emp_id>/delete/", employee_delete, name="employee_delete"),
]
