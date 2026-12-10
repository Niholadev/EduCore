
from rest_framework import serializers
from accounts.models import User, Student, Teacher


class UserSerializer(serializers.ModelSerializer):
    password = serializers.CharField(write_only=True)

    class Meta:
        model = User
        fields = [
            "id",
            "username",
            "email",
            "password",
            "role"
        ]
        read_only_fields = ["id"]

    def validate_role(self, value):
        if value == User.Role.ADMIN:
            raise serializers.ValidationError(
                "Administrator accounts cannot be self-registered."
            )
        return value

    def create(self, validated_data):
        return User.objects.create_user(**validated_data)


class StudentSerializer(serializers.ModelSerializer):
    class Meta:
        model = Student
        fields = "__all__"

    def validate_user(self, value):
        if value.role != User.Role.STUDENT:
            raise serializers.ValidationError(
                "This account is not registered as a student."
            )
        return value


class TeacherSerializer(serializers.ModelSerializer):
    class Meta:
        model = Teacher
        fields = "__all__"

    def validate_user(self, value):
        if value.role != User.Role.TEACHER:
            raise serializers.ValidationError(
                "This account is not registered as a teacher."
            )
        return value
