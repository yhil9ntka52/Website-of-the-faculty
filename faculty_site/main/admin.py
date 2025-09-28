from django.contrib import admin
from .models import Department, Program, Teacher, MainPageContent

@admin.register(Department)
class DepartmentAdmin(admin.ModelAdmin):
    list_display = ('name', 'head', 'color')

@admin.register(Program)
class ProgramAdmin(admin.ModelAdmin):
    list_display = ('name', 'code', 'coordinator_name', 'color')

admin.site.register(Teacher)
admin.site.register(MainPageContent)
