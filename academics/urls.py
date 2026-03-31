from django.urls import path
from .views import *

urlpatterns = [
    path('classes/', ClassView.as_view(), name='classes'),
    path('sections/', SectionView.as_view(), name='sections'),
    path('subjects/', SubjectView.as_view(), name='subjects'),
]