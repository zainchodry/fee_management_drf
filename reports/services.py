from django.db.models import Sum, F
from fees.models import FeeRecord, Payment, Student
from academics.models import Class


def get_overall_report():
    records = FeeRecord.objects.all()

    total_fee = records.aggregate(
        total=Sum(F('total_amount') + F('late_fee'))
    )['total'] or 0

    total_paid = records.aggregate(
        total=Sum('paid_amount')
    )['total'] or 0

    return {
        "total_fee": total_fee,
        "total_paid": total_paid,
        "remaining": total_fee - total_paid
    }


def get_student_report(student_id):
    records = FeeRecord.objects.filter(student_id=student_id)

    total_fee = records.aggregate(
        total=Sum(F('total_amount') + F('late_fee'))
    )['total'] or 0

    total_paid = records.aggregate(
        total=Sum('paid_amount')
    )['total'] or 0

    return {
        "student_id": student_id,
        "total_fee": total_fee,
        "total_paid": total_paid,
        "remaining": total_fee - total_paid
    }


def get_class_report(class_id):
    students = Student.objects.filter(class_obj_id=class_id)

    records = FeeRecord.objects.filter(student__in=students)

    total_fee = records.aggregate(
        total=Sum(F('total_amount') + F('late_fee'))
    )['total'] or 0

    total_paid = records.aggregate(
        total=Sum('paid_amount')
    )['total'] or 0

    return {
        "class_id": class_id,
        "total_fee": total_fee,
        "total_paid": total_paid,
        "remaining": total_fee - total_paid
    }


def get_monthly_report(month, year):
    records = FeeRecord.objects.filter(month=month, year=year)

    total_fee = records.aggregate(
        total=Sum(F('total_amount') + F('late_fee'))
    )['total'] or 0

    total_paid = records.aggregate(
        total=Sum('paid_amount')
    )['total'] or 0

    return {
        "month": month,
        "year": year,
        "total_fee": total_fee,
        "total_paid": total_paid,
        "remaining": total_fee - total_paid
    }