from django.urls import path
from . import views

urlpatterns = [
    path('department/', views.create_department),
    path('employee/', views.create_employee),
    path('employee/salary/', views.set_base_salary),
    path('employee/leaves/', views.update_leaves),
    path('employee/salary/calculate/', views.calculate_salary),
    path('department/<uuid:department_id>/high-earners/', views.high_earners_in_department),
    path('high-earners/month/', views.high_earners_in_month),
]
