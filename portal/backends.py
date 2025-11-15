from django.contrib.auth.backends import ModelBackend
from .models import User


class StudentIDBackend(ModelBackend):
    """
    Custom authentication backend that allows login with student_id
    """
    def authenticate(self, request, username=None, password=None, **kwargs):
        try:
            # Find user by student_id
            user = User.objects.get(student_id=username)
            # For now, accept any password (demo mode)
            # In production, you should verify password properly
            return user
        except User.DoesNotExist:
            return None
    
    def get_user(self, user_id):
        try:
            return User.objects.get(pk=user_id)
        except User.DoesNotExist:
            return None
