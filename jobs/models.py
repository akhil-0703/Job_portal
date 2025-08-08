from django.db import models
from django.contrib.auth.models import User


class Job(models.Model):
    CATEGORY_CHOICES = [
        ('IT', 'IT & Software'),
        ('HR', 'Human Resources'),
        ('MK', 'Marketing'),
        ('FN', 'Finance'),
    ]

    title = models.CharField(max_length=200)
    description = models.TextField()
    location = models.CharField(max_length=100)
    category = models.CharField(max_length=2, choices=CATEGORY_CHOICES)
    posted_by = models.ForeignKey(
        User,
        on_delete=models.CASCADE,
        related_name="posted_jobs"  # ✅ easy way to get all jobs posted by a user
    )
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return self.title


class JobApplication(models.Model):
    job = models.ForeignKey(
        Job,
        on_delete=models.CASCADE,
        related_name="applications"  # ✅ allows job.applications.all()
    )
    user = models.ForeignKey(
        User,
        on_delete=models.CASCADE,
        related_name="applications"  # ✅ allows user.applications.all()
    )
    resume = models.FileField(upload_to='resumes/')
    applied_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"{self.user.username} - {self.job.title}"
