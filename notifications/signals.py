from django.db.models.signals import post_save
from django.dispatch import receiver

from fees.models import Payment, FeeRecord
from .services import notify_user


# 💳 Payment Success Notification
@receiver(post_save, sender=Payment)
def payment_notification(sender, instance, created, **kwargs):
    if created:
        student = instance.fee_record.student
        user = student.user

        notify_user(
            user=user,
            title="Payment Successful",
            message=f"You paid {instance.amount} successfully",
            notification_type='payment_done'
        )


# ⏰ Fee Due Reminder (on update/check)
@receiver(post_save, sender=FeeRecord)
def fee_due_notification(sender, instance, **kwargs):
    if instance.status == 'pending':
        student = instance.student
        user = student.user

        notify_user(
            user=user,
            title="Fee Due Reminder",
            message=f"Your fee for {instance.month}/{instance.year} is pending",
            notification_type='fee_due'
        )