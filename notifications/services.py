from .models import Notification
from django.core.mail import send_mail


# 🔔 Create Notification
def create_notification(user, title, message, notification_type='general'):
    Notification.objects.create(
        user=user,
        title=title,
        message=message,
        notification_type=notification_type
    )


# 📧 Send Email
def send_email_notification(user, subject, message):
    send_mail(
        subject=subject,
        message=message,
        from_email="noreply@example.com",
        recipient_list=[user.email],
    )


# 🔥 Combined (DB + Email)
def notify_user(user, title, message, notification_type='general'):
    create_notification(user, title, message, notification_type)
    send_email_notification(user, title, message)