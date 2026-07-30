from django.contrib import admin
from .models import Course, Lesson, StudentEvaluation


class LessonInline(admin.TabularInline):
    model = Lesson
    extra = 1


@admin.register(Course)
class CourseAdmin(admin.ModelAdmin):

    list_display = (
        'title',
        'teacher',
        'price',
        'created_at'
    )

    inlines = [
        LessonInline
    ]


@admin.register(Lesson)
class LessonAdmin(admin.ModelAdmin):

    list_display = (
        'title',
        'course',
        'order',
        'created_at'
    )

    list_filter = (
        'course',
    )

admin.site.register(StudentEvaluation)    