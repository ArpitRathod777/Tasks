from rest_framework.decorators import api_view
from rest_framework.response import Response
from .models import Department, Employee, LeaveApplication
from .serializers import DepartmentSerializer, EmployeeSerializer, LeaveApplicationSerializer

# 1. Create Department
@api_view(['POST'])
def create_department(request):
    serializer = DepartmentSerializer(data=request.data)
    if serializer.is_valid():
        serializer.save()
        return Response(serializer.data)
    return Response(serializer.errors, status=400)

# 2. Create Employee
@api_view(['POST'])
def create_employee(request):
    serializer = EmployeeSerializer(data=request.data)
    if serializer.is_valid():
        serializer.save()
        return Response(serializer.data)
    return Response(serializer.errors, status=400)

# 3. Set Base Salary
@api_view(['POST'])
def set_base_salary(request):
    try:
        emp = Employee.objects.get(id=request.data['employee_id'])
        emp.baseSalary = request.data['base_salary']
        emp.save()
        return Response({"status": "Base salary updated"})
    except Employee.DoesNotExist:
        return Response({"error": "Employee not found"}, status=404)

# 4. Update Leaves
@api_view(['PUT'])
def update_leaves(request):
    data = request.data
    leave_obj, created = LeaveApplication.objects.get_or_create(
        employee_id=data['employee_id'],
        month=data['month'],
        year=data['year'],
        defaults={'leaves': data['leaves']}
    )
    if not created:
        leave_obj.leaves += data['leaves']
        leave_obj.save()
    return Response({"status": "Leaves updated"})

# 5. Calculate Payable Salary
@api_view(['POST'])
def calculate_salary(request):
    try:
        emp = Employee.objects.get(id=request.data['employee_id'])
        leave = LeaveApplication.objects.filter(
            employee=emp,
            month=request.data['month'],
            year=request.data['year']
        ).first()
        leaves = leave.leaves if leave else 0
        deduction = leaves * (emp.baseSalary / 25)
        payable = emp.baseSalary - deduction
        return Response({
            "employee_id": emp.id,
            "payable_salary": payable
        })
    except Employee.DoesNotExist:
        return Response({"error": "Employee not found"}, status=404)

# 6. High Earners in Department
@api_view(['GET'])
def high_earners_in_department(request, department_id):
    top_salaries = Employee.objects.filter(department_id=department_id)\
        .order_by('-baseSalary')\
        .values_list('baseSalary', flat=True)\
        .distinct()[:3]
    top_earners = Employee.objects.filter(department_id=department_id, baseSalary__in=top_salaries)
    serializer = EmployeeSerializer(top_earners, many=True)
    return Response(serializer.data)

# 7. High Earners in a Specific Month
@api_view(['GET'])
def high_earners_in_month(request):
    month = request.GET.get('month')
    year = request.GET.get('year')

    employees = Employee.objects.all()
    result = []

    for emp in employees:
        leave = LeaveApplication.objects.filter(employee=emp, month=month, year=year).first()
        leaves = leave.leaves if leave else 0
        deduction = leaves * (emp.baseSalary / 25)
        payable = emp.baseSalary - deduction
        result.append((emp, payable))

    sorted_result = sorted(result, key=lambda x: -x[1])
    top_salaries = sorted(set([r[1] for r in sorted_result]))[:3]
    top_earners = [emp for emp, sal in result if sal in top_salaries]

    serializer = EmployeeSerializer(top_earners, many=True)
    return Response(serializer.data)
