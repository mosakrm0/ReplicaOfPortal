from rest_framework import serializers
from .models import User, Course, Schedule, Registration, Grade, Fee, Exam, Announcement


class UserSerializer(serializers.ModelSerializer):
    class Meta:
        model = User
        fields = ['id', 'student_id', 'name', 'email', 'phone', 'national_id', 
                  'nationality', 'birth_place', 'faculty', 'academic_status', 
                  'semester', 'cumulative_gpa', 'credit_hours', 'date_joined']
        read_only_fields = ['id', 'date_joined']


class CourseSerializer(serializers.ModelSerializer):
    class Meta:
        model = Course
        fields = ['id', 'course_code', 'course_name', 'credit_hours', 'description']


class ScheduleSerializer(serializers.ModelSerializer):
    course = CourseSerializer(read_only=True)
    day_display = serializers.CharField(source='get_day_display', read_only=True)
    
    class Meta:
        model = Schedule
        fields = ['id', 'course', 'day', 'day_display', 'start_time', 'end_time', 'room', 'instructor']


class RegistrationSerializer(serializers.ModelSerializer):
    course = CourseSerializer(read_only=True)
    schedule = ScheduleSerializer(read_only=True)
    
    class Meta:
        model = Registration
        fields = ['id', 'student', 'course', 'schedule', 'semester', 'registration_date']
        read_only_fields = ['registration_date']


class GradeSerializer(serializers.ModelSerializer):
    course = CourseSerializer(read_only=True)
    grade_display = serializers.CharField(source='get_grade_display', read_only=True)
    
    class Meta:
        model = Grade
        fields = ['id', 'student', 'course', 'semester', 'grade', 'grade_display', 'grade_points']


class FeeSerializer(serializers.ModelSerializer):
    status_display = serializers.CharField(source='get_status_display', read_only=True)
    
    class Meta:
        model = Fee
        fields = ['id', 'student', 'description', 'amount', 'status', 'status_display', 
                  'due_date', 'paid_date']


class ExamSerializer(serializers.ModelSerializer):
    course = CourseSerializer(read_only=True)
    exam_type_display = serializers.CharField(source='get_exam_type_display', read_only=True)
    
    class Meta:
        model = Exam
        fields = ['id', 'course', 'exam_type', 'exam_type_display', 'exam_date', 
                  'exam_time', 'hall', 'notes']


class AnnouncementSerializer(serializers.ModelSerializer):
    priority_display = serializers.CharField(source='get_priority_display', read_only=True)
    
    class Meta:
        model = Announcement
        fields = ['id', 'title', 'content', 'priority', 'priority_display', 
                  'created_at', 'updated_at']
        read_only_fields = ['created_at', 'updated_at']
