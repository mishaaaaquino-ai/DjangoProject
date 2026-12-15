from django.contrib import admin

from .models import Student


@admin.register(Student)
class StudentAdmin(admin.ModelAdmin):
    list_display = ('student_id', 'full_name', 'email', 'grade_level', 'phone', 'created_at')
    list_display_links = ('student_id', 'full_name')
    search_fields = ('student_id', 'first_name', 'last_name', 'email')
    list_filter = ('grade_level', 'created_at')
    ordering = ('last_name', 'first_name')
