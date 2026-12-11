from django.urls import path, include
from rest_framework.routers import DefaultRouter

from accounts.views import (
    RegisterView,
    UserProfileView,
    UserListView,
    StudentViewSet,
    TeacherViewSet
)

router = DefaultRouter()
router.register("students", StudentViewSet, basename="student")
router.register("teachers", TeacherViewSet, basename="teacher")

urlpatterns = [
    path("register/", RegisterView.as_view(), name="register"),
    path("profile/", UserProfileView.as_view(), name="profile"),
    path("users/", UserListView.as_view(), name="user-list"),
    path("", include(router.urls)),
]