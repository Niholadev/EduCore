from django.db import models
from accounts.models import Teacher,Student
from django.core.validators import MinValueValidator, MaxValueValidator

class Course(models.Model):
    course_title = models.CharField(max_length=150)
    course_code = models.CharField(max_length=20, unique=True)
    course_description = models.TextField()
    teacher = models.ForeignKey(
        Teacher,
        on_delete=models.PROTECT,
        related_name="courses"
    )

    def __str__(self):
        return self.course_title

class Enrolment(models.Model):

    class Status(models.TextChoices):
        ACTIVE = "ACTIVE", "Active"
        COMPLETED = "COMPLETED", "Completed"
        WITHDRAWN = "WITHDRAWN", "Withdrawn"

    student = models.ForeignKey(
        Student,
        on_delete=models.PROTECT,
        related_name="enrolments"
    )

    course = models.ForeignKey(
        Course,
        on_delete=models.PROTECT,
        related_name="enrolments"
    )

    enrolment_date = models.DateField(auto_now_add=True)

    enrolment_status = models.CharField(
        max_length=10,
        choices=Status.choices,
        default=Status.ACTIVE
    )

    class Meta:
        constraints = [
            models.UniqueConstraint(
                fields=["student", "course"],
                name="unique_student_course_enrolment"
            )
        ]

    def __str__(self):
        return f"{self.student} - {self.course}"



class Attendance(models.Model):

    class Status(models.TextChoices):
        PRESENT = "PRESENT", "Present"
        ABSENT = "ABSENT", "Absent"
        LATE = "LATE", "Late"

    enrolment = models.ForeignKey(
        Enrolment,
        on_delete=models.PROTECT,
        related_name="attendance_records"
    )

    attendance_date = models.DateField()

    attendance_status = models.CharField(
        max_length=10,
        choices=Status.choices
    )

    class Meta:
        constraints = [
            models.UniqueConstraint(
                fields=["enrolment", "attendance_date"],
                name="unique_enrolment_attendance_date"
            )
        ]

    def __str__(self):
        return f"{self.enrolment} - {self.attendance_date}"



class Result(models.Model):
    enrolment = models.ForeignKey(
        Enrolment,
        on_delete=models.PROTECT,
        related_name="results"
    )

    assessment_name = models.CharField(max_length=100)

    score = models.DecimalField(
        max_digits=5,
        decimal_places=2,
        validators=[
            MinValueValidator(0),
            MaxValueValidator(100)
            ]
        )

    def __str__(self):
        return f"{self.enrolment} - {self.assessment_name}"




# Create your models here.
