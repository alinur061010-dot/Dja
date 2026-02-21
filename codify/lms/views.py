from django.shortcuts import render, get_object_or_404, redirect
from django.db.models import Sum
from .models import *
from .forms import *

def info_student(request):
    students = Student.objects.all()
    return render(request,'index.html',{'students':students})


def task_info(request):
    tasks = Task.objects.all()
    return render(request, 'task.html', {'tasks': tasks})


def visit_info(request):
    visits = Visit.objects.all()
    return render(request,'visit.html',{'visits':visits})


def student_detail(request, pk):
    student = get_object_or_404(Student, pk=pk)
    tasks = Task.objects.filter(student=student)
    visits = Visit.objects.filter(student=student)

    total_codecoin = tasks.aggregate(Sum('codecoin'))['codecoin__sum'] or 0

    context = {
        'student': student,
        'tasks': tasks,
        'visits': visits,
        'total_codecoin': total_codecoin
    }

    return render(request, 'student_detail.html', context)


def student_rating(request):
    students = Student.objects.annotate(
        total_coin=Sum('task__codecoin')
    ).order_by('-total_coin')

    return render(request, 'rating.html', {'students': students})


# добавление студента
def add_student(request):
    if request.method == "POST":
        form = StudentForm(request.POST, request.FILES)
        if form.is_valid():
            form.save()
            return redirect('student')
    else:
        form = StudentForm()

    return render(request, 'add_student.html', {'form': form})


# добавление задания
def add_task(request):
    if request.method == "POST":
        form = TaskForm(request.POST)
        if form.is_valid():
            form.save()
            return redirect('task')
    else:
        form = TaskForm()

    return render(request, 'add_task.html', {'form': form})


# добавление посещения
def add_visit(request):
    if request.method == "POST":
        form = VisitForm(request.POST)
        if form.is_valid():
            form.save()
            return redirect('visit')
    else:
        form = VisitForm()

    return render(request, 'add_visit.html', {'form': form})