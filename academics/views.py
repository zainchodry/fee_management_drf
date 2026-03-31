from rest_framework.views import APIView
from rest_framework.response import Response
from rest_framework.permissions import IsAuthenticated
from accounts.models import User
from .models import *
from .serializers import *


class ClassView(APIView):
    permission_classes = [IsAuthenticated]

    def post(self, request):
        serializer = ClassSerializer(data=request.data)
        if serializer.is_valid():
            serializer.save()
            return Response(serializer.data)
        return Response(serializer.errors)

    def get(self, request):
        return Response(ClassSerializer(Class.objects.all(), many=True).data)


class SectionView(APIView):
    permission_classes = [IsAuthenticated]

    def post(self, request):
        serializer = SectionSerializer(data=request.data)
        if serializer.is_valid():
            serializer.save()
            return Response(serializer.data)
        return Response(serializer.errors)

    def get(self, request):
        return Response(SectionSerializer(Section.objects.all(), many=True).data)


class SubjectView(APIView):
    permission_classes = [IsAuthenticated]

    def post(self, request):
        serializer = SubjectSerializer(data=request.data)
        if serializer.is_valid():
            serializer.save()
            return Response(serializer.data)

    def get(self, request):
        return Response(SubjectSerializer(Subject.objects.all(), many=True).data)