from rest_framework.views import APIView
from rest_framework.response import Response
from rest_framework.permissions import IsAuthenticated
from django.shortcuts import get_object_or_404
from django.db.models import Sum, F

from .models import *
from .serializers import *
from .permissions import *
from .services import *

class StudentView(APIView):
    permission_classes = [IsAuthenticated, IsAdminOrAccountant]

    def post(self, request):
        serializer = StudentSerializer(data=request.data)
        if serializer.is_valid():
            serializer.save()
            return Response(serializer.data)
        return Response(serializer.errors)

    def get(self, request):
        students = Student.objects.all()
        return Response(StudentSerializer(students, many=True).data)


class FeeStructureView(APIView):
    permission_classes = [IsAuthenticated, IsAdminOrAccountant]

    def post(self, request):
        serializer = FeeStructureSerializer(data=request.data)
        if serializer.is_valid():
            serializer.save()
            return Response(serializer.data)

    def get(self, request):
        return Response(FeeStructureSerializer(FeeStructure.objects.all(), many=True).data)


class GenerateFeeView(APIView):
    permission_classes = [IsAuthenticated, IsAdminOrAccountant]

    def post(self, request):
        student_id = request.data.get('student')
        fee_structure_id = request.data.get('fee_structure')
        month = request.data.get('month')
        year = request.data.get('year')
        due_date = request.data.get('due_date')

        student = Student.objects.get(id=student_id)
        fee_structure = FeeStructure.objects.get(id=fee_structure_id)

        record, created = FeeRecord.objects.get_or_create(
            student=student,
            month=month,
            year=year,
            defaults={
                'fee_structure': fee_structure,
                'total_amount': fee_structure.amount,
                'due_date': due_date
            }
        )

        return Response({"msg": "Fee generated"})


class PaymentView(APIView):
    permission_classes = [IsAuthenticated, IsAdminOrAccountant]

    def post(self, request):
        fee_record = get_object_or_404(FeeRecord, id=request.data.get('fee_record'))

        amount = float(request.data.get('amount'))

        Payment.objects.create(
            fee_record=fee_record,
            amount=amount
        )

        fee_record.paid_amount += amount
        fee_record.save()

        update_fee_record_status(fee_record)

        return Response({"msg": "Payment added"})
    
class StudentDashboardView(APIView):
    permission_classes = [IsAuthenticated, IsStudent]

    def get(self, request):
        student = get_object_or_404(Student, user=request.user)

        records = FeeRecord.objects.filter(student=student).order_by('-year', '-month')

        totals = records.aggregate(
            total_fee=Sum(F('total_amount') + F('late_fee')),
            total_paid=Sum('paid_amount')
        )

        total_fee = totals['total_fee'] or 0
        total_paid = totals['total_paid'] or 0
        remaining = total_fee - total_paid

        monthly_data = []
        for record in records:
            monthly_data.append({
                "id": record.id,
                "month": record.month,
                "year": record.year,
                "total": float(record.total_amount + record.late_fee),
                "paid": float(record.paid_amount),
                "remaining": float((record.total_amount + record.late_fee) - record.paid_amount),
                "status": record.status,
                "due_date": record.due_date,
            })

        payments = Payment.objects.filter(
            fee_record__student=student
        ).order_by('-payment_date')

        payment_history = [
            {
                "id": p.id,
                "amount": float(p.amount),
                "date": p.payment_date,
                "fee_record": p.fee_record.id,
            }
            for p in payments
        ]

        return Response({
            "student": {
                "id": student.id,
                "student_id": student.student_id,
                "class": student.class_name,
            },
            "summary": {
                "total_fee": float(total_fee),
                "total_paid": float(total_paid),
                "remaining": float(remaining),
            },
            "monthly_records": monthly_data,
            "payment_history": payment_history
        })