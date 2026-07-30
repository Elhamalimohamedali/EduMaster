from django.contrib.auth.decorators import login_required
from django.shortcuts import render, get_object_or_404, redirect

from .forms import CourseForm
from .models import Course
from .models import StudentEvaluation


def course_list(request):
    courses = Course.objects.all()

    return render(
        request,
        "courses/course_list.html",
        {
            "courses": courses
        }
    )


def course_detail(request, id):
    course = get_object_or_404(Course, id=id)

    evaluations = []

    if request.user.is_authenticated and request.user.role == "student":
        evaluations = StudentEvaluation.objects.filter(
            student=request.user,
            lesson__course=course
        ).order_by("-created_at")

    return render(
        request,
        "courses/course_detail.html",
        {
            "course": course,
            "lessons": course.lessons.all(),
            "evaluations": evaluations,
        }
         )


@login_required
def add_course(request):

    if request.user.role != "teacher":
        return redirect("courses:course_list")

    if request.method == "POST":

        form = CourseForm(request.POST, request.FILES)

        if form.is_valid():

            course = form.save(commit=False)

            course.teacher = request.user

            course.save()

            return redirect("dashboard:dashboard")

    else:

        form = CourseForm()

    return render(
        request,
        "courses/add_course.html",
        {
            "form": form
        }
    )
from .forms import LessonForm
from .models import Lesson

@login_required
def add_lesson(request, course_id):

    course = get_object_or_404(Course, id=course_id)

    if request.user != course.teacher:
        return redirect("courses:course_detail", id=course.id)

    if request.method == "POST":
        form = LessonForm(request.POST, request.FILES)

        if form.is_valid():
            lesson = form.save(commit=False)
            lesson.course = course
            lesson.save()
            return redirect("courses:course_detail", id=course.id)

    else:
        form = LessonForm()

    return render(
        request,
        "courses/add_lesson.html",
        {
            "form": form,
            "course": course,
        }
    )
@login_required
def delete_course(request, course_id):

    course = get_object_or_404(Course, id=course_id)

    if request.user != course.teacher:
        return redirect("courses:course_detail", id=course.id)

    if request.method == "POST":
        course.delete()
        return redirect("dashboard:dashboard")

    return render(
        request,
        "courses/delete_course_confirm.html",
        {"course": course}
    )