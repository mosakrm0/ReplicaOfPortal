from django.contrib import admin
from .models import User, Course, Schedule, Registration, Grade, Fee, Exam, Announcement


@admin.register(User)
class UserAdmin(admin.ModelAdmin):
    list_display = ['student_id', 'name', 'faculty', 'semester', 'cumulative_gpa', 'is_active']
    list_filter = ['faculty', 'semester', 'academic_status', 'is_active']
    search_fields = ['student_id', 'name', 'email']
    ordering = ['student_id']


@admin.register(Course)
class CourseAdmin(admin.ModelAdmin):
    list_display = ['course_code', 'course_name', 'credit_hours']
    search_fields = ['course_code', 'course_name']
    ordering = ['course_code']


@admin.register(Schedule)
class ScheduleAdmin(admin.ModelAdmin):
    list_display = ['course', 'day', 'start_time', 'end_time', 'room', 'instructor']
    list_filter = ['day']
    search_fields = ['course__course_code', 'course__course_name', 'instructor']


@admin.register(Registration)
class RegistrationAdmin(admin.ModelAdmin):
    list_display = ['student', 'course', 'semester', 'registration_date']
    list_filter = ['semester', 'registration_date']
    search_fields = ['student__name', 'student__student_id', 'course__course_code']
    date_hierarchy = 'registration_date'


@admin.register(Grade)
class GradeAdmin(admin.ModelAdmin):
    list_display = ['student', 'course', 'semester', 'grade', 'grade_points']
    list_filter = ['semester', 'grade']
    search_fields = ['student__name', 'student__student_id', 'course__course_code']


@admin.register(Fee)
class FeeAdmin(admin.ModelAdmin):
    list_display = ['student', 'description', 'amount', 'status', 'due_date']
    list_filter = ['status', 'due_date']
    search_fields = ['student__name', 'student__student_id', 'description']
    date_hierarchy = 'due_date'


@admin.register(Exam)
class ExamAdmin(admin.ModelAdmin):
    list_display = ['course', 'exam_type', 'exam_date', 'exam_time', 'hall']
    list_filter = ['exam_type', 'exam_date']
    search_fields = ['course__course_code', 'course__course_name']
    date_hierarchy = 'exam_date'


@admin.register(Announcement)
class AnnouncementAdmin(admin.ModelAdmin):
    list_display = ['title', 'priority', 'created_at']
    list_filter = ['priority', 'created_at']
    search_fields = ['title', 'content']
    date_hierarchy = 'created_at'
