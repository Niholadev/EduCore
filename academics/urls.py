from django.urls import path, include
from rest_framework.routers import DefaultRouter
from academics.views import CourseViewSet,EnrolmentViewSet

router = DefaultRouter()
router.register("courses", CourseViewSet, basename="course")
router.register("enrolments", EnrolmentViewSet, basename="enrolment")

urlpatterns = [
    path("", include(router.urls)),
]