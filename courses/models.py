from django.db import models
from accounts.models import User


class Course(models.Model):

    title = models.CharField(
        max_length=200
    )

    description = models.TextField(
        blank=True
    )

    teacher = models.ForeignKey(
        User,
        on_delete=models.CASCADE,
        related_name="courses"
    )

    image = models.ImageField(
        upload_to="courses/",
        null=True,
        blank=True
    )

    price = models.DecimalField(
        max_digits=8,
        decimal_places=2,
        default=0
    )

    created_at = models.DateTimeField(
        auto_now_add=True
    )

    updated_at = models.DateTimeField(
        auto_now=True
    )


    def __str__(self):
        return self.title



class Lesson(models.Model):

    course = models.ForeignKey(
        Course,
        on_delete=models.CASCADE,
        related_name="lessons"
    )

    title = models.CharField(
        max_length=200
    )

    description = models.TextField(
        blank=True
    )

    video_url = models.URLField(
        blank=True
    )

    file = models.FileField(
        upload_to="lessons/",
        null=True,
        blank=True
    )

    order = models.PositiveIntegerField(
        default=1
    )

    created_at = models.DateTimeField(
        auto_now_add=True
    )


    def __str__(self):
        return self.title
class StudentEvaluation(models.Model):
    RATE_CHOICES = [
        ("excellent", "ممتاز"),
        ("very_good", "جيد جدًا"),
        ("good", "جيد"),
        ("weak", "ضعيف"),
    ]

    student = models.ForeignKey(
        User,
        on_delete=models.CASCADE,
        related_name="evaluations",
        limit_choices_to={"role": "student"},
    )

    teacher = models.ForeignKey(
        User,
        on_delete=models.CASCADE,
        related_name="given_evaluations",
        limit_choices_to={"role": "teacher"},
    )

    lesson = models.ForeignKey(
        Lesson,
        on_delete=models.CASCADE,
        related_name="evaluations",
    )

    rate = models.CharField(
        max_length=20,
        choices=RATE_CHOICES,
    )

    homework = models.BooleanField(default=False)

    note = models.TextField(
        blank=True
    )

    created_at = models.DateTimeField(
        auto_now_add=True
    )

    def __str__(self):
        return f"{self.student.username} - {self.lesson.title}"