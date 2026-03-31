from django.urls import path
from .views import *

urlpatterns = [
    path('students/', StudentView.as_view()),
    path('fee-structures/', FeeStructureView.as_view()),
    path('generate-fee/', GenerateFeeView.as_view()),
    path('payment/', PaymentView.as_view()),
    path('dashboard/', StudentDashboardView.as_view()),
]