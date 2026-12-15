from django.shortcuts import render
from students.models import Student
from teachers.models import Teacher

def landing(request):
    return render(request, 'core/landing.html')

def dashboard(request):
    return render(request, 'core/dashboard.html', {
        'student_count': Student.objects.count(), 'teacher_count': Teacher.objects.count(),
        'recent_students': Student.objects.order_by('-created_at')[:5],
    })
