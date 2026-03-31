from rest_framework.views import APIView
from rest_framework.response import Response
from rest_framework.permissions import IsAuthenticated

from .services import *


class OverallReportView(APIView):
    permission_classes = [IsAuthenticated]

    def get(self, request):
        data = get_overall_report()
        return Response(data)


class StudentReportView(APIView):
    permission_classes = [IsAuthenticated]

    def get(self, request, student_id):
        data = get_student_report(student_id)
        return Response(data)


class ClassReportView(APIView):
    permission_classes = [IsAuthenticated]

    def get(self, request, class_id):
        data = get_class_report(class_id)
        return Response(data)


class MonthlyReportView(APIView):
    permission_classes = [IsAuthenticated]

    def get(self, request):
        month = request.query_params.get('month')
        year = request.query_params.get('year')

        data = get_monthly_report(month, year)
        return Response(data)