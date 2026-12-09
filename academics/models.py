from django.db import models
from accounts.models import Teacher
from accounts.models import Student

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
    student = models.ForeignKey(
        Student,
        on_delete=models.CASCADE,
        related_name="student_profile"
    )
    course = models.ForeignKey(
        Course,
        on_delete=models.CASCADE,
        
    )




# Create your models here.
