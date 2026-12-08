
from django.db import models

class CourseRegistration(models.Model):

    registration_id = models.AutoField(primary_key=True)
    student_name = models.CharField(max_length=100)
    email = models.EmailField(unique=True)
    phone = models.CharField(max_length=15)
    course_name = models.CharField(max_length=120)
    semester = models.CharField(max_length=30)
    enrollment_date = models.DateField()
    status = models.CharField(max_length=20, default="Registered")
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return self.student_name
