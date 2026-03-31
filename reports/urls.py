from django.urls import path
from .views import *

urlpatterns = [
    path('overall/', OverallReportView.as_view(), name='overall-report'),
    path('student/<int:student_id>/', StudentReportView.as_view(), name='student-report'),
    path('class/<int:class_id>/', ClassReportView.as_view(), name='class-report'),
    path('monthly/', MonthlyReportView.as_view(), name='monthly-report'),
]