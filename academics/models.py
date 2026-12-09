from django.db import models
from accounts.models import Teacher,Student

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





# Create your models here.
