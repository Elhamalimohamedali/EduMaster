from django.contrib.auth.decorators import login_required
from django.shortcuts import get_object_or_404, redirect

from courses.models import Course
from .models import Enrollment


@login_required
def enroll_course(request, course_id):

    course = get_object_or_404(
        Course,
        id=course_id
    )

    Enrollment.objects.get_or_create(
        student=request.user,
        course=course
    )

    return redirect(
        "course_detail",
        id=course.id
    )