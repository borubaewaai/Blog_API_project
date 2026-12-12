from rest_framework import generics, permissions

from .serializers import RegisterSerializer
from .tasks import send_welcome_email


class RegisterView(generics.CreateAPIView):
    serializer_class = RegisterSerializer
    permission_classes = (permissions.AllowAny,)

    def perform_create(self, serializer):
        user = serializer.save()
        send_welcome_email.delay(user.id)