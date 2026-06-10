"""Custom middleware — sets request.user from session, bypassing Django's auth"""
from .models import User


class CustomAuthMiddleware:
    def __init__(self, get_response):
        self.get_response = get_response

    def __call__(self, request):
        def get_user():
            user_id = request.session.get('_custom_user_id')
            if user_id:
                try:
                    return User.objects.get(pk=user_id)
                except User.DoesNotExist:
                    pass
            return AnonymousUser()
        
        from django.utils.functional import SimpleLazyObject
        request.user = SimpleLazyObject(get_user)
        return self.get_response(request)


class AnonymousUser:
    is_active = False
    is_anonymous = True
    is_authenticated = False
    role = '游客'
    username = '游客'
    pk = None
    user_id = None

    def __str__(self):
        return 'AnonymousUser'
