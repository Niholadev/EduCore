from django.shortcuts import render

from rest_framework import viewsets
from academics.models import Course
from academics.serializers import CourseSerializer
from accounts.permissions import IsAdmin


class CourseViewSet(viewsets.ModelViewSet):
    queryset = Course.objects.select_related("teacher", "teacher__user").all()
    serializer_class = CourseSerializer
    permission_classes = [IsAdmin]
# Create your views here.
