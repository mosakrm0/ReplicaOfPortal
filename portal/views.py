from django.shortcuts import render
from rest_framework import viewsets, permissions
from rest_framework.decorators import action
from rest_framework.response import Response
from .models import User, Course, Schedule, Registration, Grade, Fee, Exam, Announcement
from .serializers import (
    UserSerializer, CourseSerializer, ScheduleSerializer, 
    RegistrationSerializer, GradeSerializer, FeeSerializer,
    ExamSerializer, AnnouncementSerializer
)


class IsOwnerOrReadOnly(permissions.BasePermission):
    """
    Custom permission to only allow owners of an object to edit it.
    """
    def has_object_permission(self, request, view, obj):
        if request.method in permissions.SAFE_METHODS:
            return True
        return obj.student == request.user


class UserViewSet(viewsets.ReadOnlyModelViewSet):
    """
    API endpoint for users (students)
    """
    queryset = User.objects.all()
    serializer_class = UserSerializer
    permission_classes = [permissions.IsAuthenticated]
    
    @action(detail=False, methods=['get'])
    def me(self, request):
        """Get current user profile"""
        serializer = self.get_serializer(request.user)
        return Response(serializer.data)


class CourseViewSet(viewsets.ReadOnlyModelViewSet):
    """
    API endpoint for courses
    """
    queryset = Course.objects.all()
    serializer_class = CourseSerializer
    permission_classes = [permissions.IsAuthenticatedOrReadOnly]


class ScheduleViewSet(viewsets.ReadOnlyModelViewSet):
    """
    API endpoint for schedules
    """
    queryset = Schedule.objects.select_related('course').all()
    serializer_class = ScheduleSerializer
    permission_classes = [permissions.IsAuthenticatedOrReadOnly]
    
    @action(detail=False, methods=['get'])
    def my_schedule(self, request):
        """Get current student's schedule"""
        registrations = Registration.objects.filter(
            student=request.user
        ).select_related('schedule__course')
        schedules = [reg.schedule for reg in registrations]
        serializer = self.get_serializer(schedules, many=True)
        return Response(serializer.data)


class RegistrationViewSet(viewsets.ModelViewSet):
    """
    API endpoint for course registrations
    """
    queryset = Registration.objects.select_related('course', 'schedule').all()
    serializer_class = RegistrationSerializer
    permission_classes = [permissions.IsAuthenticated, IsOwnerOrReadOnly]
    
    def get_queryset(self):
        """Filter registrations by current user"""
        return Registration.objects.filter(
            student=self.request.user
        ).select_related('course', 'schedule__course')


class GradeViewSet(viewsets.ReadOnlyModelViewSet):
    """
    API endpoint for grades
    """
    queryset = Grade.objects.select_related('course').all()
    serializer_class = GradeSerializer
    permission_classes = [permissions.IsAuthenticated]
    
    def get_queryset(self):
        """Filter grades by current user"""
        return Grade.objects.filter(
            student=self.request.user
        ).select_related('course')


class FeeViewSet(viewsets.ReadOnlyModelViewSet):
    """
    API endpoint for fees
    """
    queryset = Fee.objects.all()
    serializer_class = FeeSerializer
    permission_classes = [permissions.IsAuthenticated]
    
    def get_queryset(self):
        """Filter fees by current user"""
        return Fee.objects.filter(student=self.request.user)


class ExamViewSet(viewsets.ReadOnlyModelViewSet):
    """
    API endpoint for exams
    """
    queryset = Exam.objects.select_related('course').all()
    serializer_class = ExamSerializer
    permission_classes = [permissions.IsAuthenticatedOrReadOnly]
    
    @action(detail=False, methods=['get'])
    def my_exams(self, request):
        """Get exams for current student's registered courses"""
        registrations = Registration.objects.filter(student=request.user)
        course_ids = registrations.values_list('course_id', flat=True)
        exams = Exam.objects.filter(course_id__in=course_ids).select_related('course')
        serializer = self.get_serializer(exams, many=True)
        return Response(serializer.data)


class AnnouncementViewSet(viewsets.ReadOnlyModelViewSet):
    """
    API endpoint for announcements
    """
    queryset = Announcement.objects.all()
    serializer_class = AnnouncementSerializer
    permission_classes = [permissions.IsAuthenticatedOrReadOnly]


# Template views
def login_view(request):
    """Login page with authentication"""
    from django.contrib.auth import authenticate, login
    from django.shortcuts import redirect
    
    if request.method == 'POST':
        username = request.POST.get('username')
        password = request.POST.get('password')
        
        # Use custom authentication backend
        user = authenticate(request, username=username, password=password)
        if user is not None:
            login(request, user, backend='portal.backends.StudentIDBackend')
            return redirect('/')
    
    return render(request, 'login.html')


def logout_view(request):
    """Logout and redirect to login"""
    from django.contrib.auth import logout
    from django.shortcuts import redirect
    
    logout(request)
    return redirect('/login/')


def dashboard(request):
    """Dashboard page"""
    return render(request, 'dashboard.html')


def schedule(request):
    """Schedule page"""
    return render(request, 'schedule.html')


def registration(request):
    """Registration page"""
    return render(request, 'registration.html')


def fees(request):
    """Fees page"""
    return render(request, 'fees.html')


def academic_record(request):
    """Academic record page"""
    return render(request, 'academic_record.html')


def exam_schedule(request):
    """Exam schedule page"""
    return render(request, 'exam_schedule.html')


def announcements(request):
    """Announcements page"""
    return render(request, 'announcements.html')


def gpa_calculator(request):
    """GPA calculator page"""
    return render(request, 'gpa_calculator.html')


def change_password(request):
    """Change password page"""
    return render(request, 'change_password.html')
