from django.contrib import messages
from django.shortcuts import get_object_or_404, redirect, render
from .forms import TeacherForm
from .models import Teacher

def teacher_list(request):
    query = request.GET.get('q', '').strip()
    teachers = Teacher.objects.all()
    if query:
        teachers = teachers.filter(first_name__icontains=query) | teachers.filter(last_name__icontains=query) | teachers.filter(employee_id__icontains=query)
    return render(request, 'teachers/list.html', {'teachers': teachers, 'query': query})

def teacher_create(request):
    form = TeacherForm(request.POST or None)
    if form.is_valid():
        form.save(); messages.success(request, 'Teacher added successfully.'); return redirect('teacher-list')
    return render(request, 'teachers/form.html', {'form': form, 'title': 'Add teacher', 'button': 'Add teacher'})

def teacher_update(request, pk):
    teacher = get_object_or_404(Teacher, pk=pk)
    form = TeacherForm(request.POST or None, instance=teacher)
    if form.is_valid():
        form.save(); messages.success(request, 'Teacher updated successfully.'); return redirect('teacher-list')
    return render(request, 'teachers/form.html', {'form': form, 'title': 'Edit teacher', 'button': 'Save changes'})

def teacher_delete(request, pk):
    teacher = get_object_or_404(Teacher, pk=pk)
    if request.method == 'POST':
        teacher.delete(); messages.success(request, 'Teacher removed.'); return redirect('teacher-list')
    return render(request, 'teachers/delete.html', {'teacher': teacher})
