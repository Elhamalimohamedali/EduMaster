from django.urls import path
from . import views
app_name ='enrollments'

urlpatterns = [
    path(
        "course/<int:course_id>/",
        views.enroll_course,
        name="enroll_course",
    ),
]