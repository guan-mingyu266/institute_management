"""Custom authentication backend for the User model (non-AbstractUser)"""
from django.contrib.auth.backends import BaseBackend
from .models import User


class PasswordAuthBackend(BaseBackend):
    """Authenticate against the custom User model using password hashing"""

    def authenticate(self, request, username=None, password=None):
        try:
            user = User.objects.get(username=username, status='正常')
            if user.check_password(password):
                return user
        except User.DoesNotExist:
            return None
        return None

    def get_user(self, user_id):
        try:
            return User.objects.get(pk=user_id)
        except User.DoesNotExist:
            return None

    def has_perm(self, user_obj, perm, obj=None):
        return user_obj.role == '管理员'
