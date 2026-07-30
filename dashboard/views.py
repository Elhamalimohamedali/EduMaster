from django.contrib.auth.decorators import login_required
from django.shortcuts import render

from courses.models import Course
from enrollments.models import Enrollment


@login_required
def dashboard(request):

    # إذا كان المستخدم مدرس
    if request.user.role == "teacher":

        my_courses = Course.objects.filter(
            teacher=request.user
        )

        total_courses = my_courses.count()

        total_students = Enrollment.objects.filter(
            course__teacher=request.user
        ).count()

        context = {
            "courses": my_courses,
            "total_courses": total_courses,
            "total_students": total_students,
        }

        return render(
            request,
            "dashboard/teacher_dashboard.html",
            context,
        )

    # إذا كان المستخدم طالب
    my_enrollments = Enrollment.objects.filter(
        student=request.user
    )

    context = {
        "enrollments": my_enrollments,
    }

    return render(
        request,
        "dashboard/student_dashboard.html",
        context,
    )