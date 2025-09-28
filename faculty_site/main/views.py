from django.shortcuts import render, get_object_or_404
from .models import Department, Program, Teacher, MainPageContent

def main_page(request):
    about = MainPageContent.objects.first()
    return render(request, 'main.html', {'about': about})

def programs_list(request):
    programs = Program.objects.all()
    return render(request, 'programs_list.html', {'programs': programs})

def program_detail(request, id):
    program = get_object_or_404(Program, id=id)
    return render(request, 'program_detail.html', {'program': program})

def departments_list(request):
    departments = Department.objects.all()
    return render(request, 'departments_list.html', {'departments': departments})

def department_detail(request, id):
    department = get_object_or_404(Department, id=id)
    teachers = department.teachers.all()
    programs = department.programs.all()
    return render(request, 'department_detail.html', {
        'department': department,
        'teachers': teachers,
        'programs': programs
    })
