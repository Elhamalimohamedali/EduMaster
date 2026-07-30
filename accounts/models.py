from django.db import models
from django.contrib.auth.models import AbstractUser

class User(AbstractUser):
    ROLE_CHOICES = [
        ("teacher", "Teacher"),
        ("student", "Student"),
    ]

    role = models.CharField(
        max_length=20,
        choices=ROLE_CHOICES,
        default="student",
    )

    phone = models.CharField(max_length=20, blank=True)

    level = models.CharField(
        max_length=50,
        blank=True,
        default=""
    )

    def __str__(self):
        return self.username