from rest_framework.authentication import BaseAuthentication
from django.contrib.auth.models import User
from rest_framework.exceptions import AuthenticationFailed

class CustomTokenAuthentication(BaseAuthentication):
    def authenticate(self, request):
        token = request.headers.get('Authorization')

        if not token:
            return None  # No token = move to next authentication

        try:
            token = token.split(" ")[1]  # Bearer <token>
        except:
            raise AuthenticationFailed("Invalid token format")

        try:
            user = User.objects.get(username=token)  # simple example
        except User.DoesNotExist:
            raise AuthenticationFailed("User not found")

        return (user, None)