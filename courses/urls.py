from django.urls import path
from . import views
app_name ='courses'

urlpatterns = [

    path("", views.course_list, name="course_list"),

    path("add/", views.add_course, name="add_course"),

    path("<int:id>/", views.course_detail, name="course_detail"),

    path("<int:course_id>/add-lesson/", views.add_lesson, name="add_lesson"),
    path("<int:course_id>/delete/", views.delete_course, name="delete_course"),
]