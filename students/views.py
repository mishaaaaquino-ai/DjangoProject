from django.contrib import messages
from django.shortcuts import get_object_or_404, redirect, render
from .forms import StudentForm
from .models import Student

def student_list(request):
    query = request.GET.get('q', '').strip()
    students = Student.objects.all()
    if query:
        students = students.filter(first_name__icontains=query) | students.filter(last_name__icontains=query) | students.filter(student_id__icontains=query)
    return render(request, 'students/list.html', {'students': students, 'query': query})

def student_create(request):
    form = StudentForm(request.POST or None)
    if form.is_valid():
        form.save(); messages.success(request, 'Student added successfully.'); return redirect('student-list')
    return render(request, 'students/form.html', {'form': form, 'title': 'Add student', 'button': 'Add student'})

def student_update(request, pk):
    student = get_object_or_404(Student, pk=pk)
    form = StudentForm(request.POST or None, instance=student)
    if form.is_valid():
        form.save(); messages.success(request, 'Student updated successfully.'); return redirect('student-list')
    return render(request, 'students/form.html', {'form': form, 'title': 'Edit student', 'button': 'Save changes'})

def student_delete(request, pk):
    student = get_object_or_404(Student, pk=pk)
    if request.method == 'POST':
        student.delete(); messages.success(request, 'Student removed.'); return redirect('student-list')
    return render(request, 'students/delete.html', {'student': student})
