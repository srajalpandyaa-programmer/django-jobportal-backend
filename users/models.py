from django.contrib.auth.models import AbstractUser
from django.db import models

class User(AbstractUser):
    ROLE_CHOICES = (
        ("seeker", "Job Seeker"),
        ("employer", "Employer"),
        ("admin", "Admin"),
    )
    role = models.CharField(max_length=20, choices=ROLE_CHOICES, default="seeker")
    resume = models.FileField(upload_to="resumes/", null=True, blank=True)
    company_name = models.CharField(max_length=255, null=True, blank=True)
