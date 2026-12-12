from django.shortcuts import render

from rest_framework import viewsets
from academics.models import Course, Enrolment
from academics.serializers import CourseSerializer,EnrolmentSerializer
from accounts.permissions import IsAdmin


class CourseViewSet(viewsets.ModelViewSet):
    queryset = Course.objects.select_related("teacher", "teacher__user").all()
    serializer_class = CourseSerializer
    permission_classes = [IsAdmin]

class EnrolmentViewSet(viewsets.ModelViewSet):
    queryset = Enrolment.objects.select_related(
        "student",
        "student__user",
        "course",
        "course__teacher"
    ).all()

    serializer_class = EnrolmentSerializer
    permission_classes = [IsAdmin]
# Create your views here.
