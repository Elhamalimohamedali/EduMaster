from django.shortcuts import render
from courses.models import Course

def home(request):
    courses = Course.objects.all()[:6]
    return render(request, "home.html", {"courses": courses})