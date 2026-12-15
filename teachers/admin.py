from django.contrib import admin

from .models import Teacher


@admin.register(Teacher)
class TeacherAdmin(admin.ModelAdmin):
    list_display = ('employee_id', 'full_name', 'email', 'subject', 'phone', 'hire_date')
    list_display_links = ('employee_id', 'full_name')
    search_fields = ('employee_id', 'first_name', 'last_name', 'email', 'subject')
    list_filter = ('subject', 'hire_date')
    ordering = ('last_name', 'first_name')
