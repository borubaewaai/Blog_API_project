from celery import shared_task
from django.conf import settings
from django.core.mail import send_mail

from .models import User


@shared_task
def send_welcome_email(user_id):
    user = User.objects.get(pk=user_id)
    send_mail(
        subject="Добро пожаловать в Blog API!",
        message=f"Здравствуйте, {user.email}!\n\nСпасибо за регистрацию в Blog API.",
        from_email=settings.DEFAULT_FROM_EMAIL,
        recipient_list=[user.email],
    )