from django.contrib import admin

# Register your models here.
from .models import Subject, Teacher, Group_of_students, Student, Grade, Schedule
admin.site.register(Subject)
admin.site.register(Teacher)
admin.site.register(Group_of_students)
admin.site.register(Student)
admin.site.register(Grade)
admin.site.register(Schedule)
