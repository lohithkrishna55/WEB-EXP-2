

from django.contrib import admin
from .models import CourseRegistration

class CourseRegistrationAdmin(admin.ModelAdmin):
    list_display = (
        'registration_id',
        'student_name',
        'email',
        'phone',
        'course_name',
        'semester',
        'enrollment_date',
        'status',
    )

admin.site.register(CourseRegistration, CourseRegistrationAdmin)
