from django.urls import path, include
from rest_framework.routers import DefaultRouter
from . import views

# API Router
router = DefaultRouter()
router.register(r'users', views.UserViewSet)
router.register(r'courses', views.CourseViewSet)
router.register(r'schedules', views.ScheduleViewSet)
router.register(r'registrations', views.RegistrationViewSet)
router.register(r'grades', views.GradeViewSet)
router.register(r'fees', views.FeeViewSet)
router.register(r'exams', views.ExamViewSet)
router.register(r'announcements', views.AnnouncementViewSet)

app_name = 'portal'

urlpatterns = [
    # API endpoints
    path('api/', include(router.urls)),
    
    # Template views
    path('', views.dashboard, name='dashboard'),
    path('schedule/', views.schedule, name='schedule'),
    path('registration/', views.registration, name='registration'),
    path('fees/', views.fees, name='fees'),
    path('academic-record/', views.academic_record, name='academic_record'),
    path('exam-schedule/', views.exam_schedule, name='exam_schedule'),
    path('announcements/', views.announcements, name='announcements'),
    path('gpa-calculator/', views.gpa_calculator, name='gpa_calculator'),
    path('change-password/', views.change_password, name='change_password'),
]
