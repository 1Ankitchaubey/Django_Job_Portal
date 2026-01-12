from django.db import models
from django.utils import timezone

class Job(models.Model):
    title = models.CharField(max_length=100)
    description = models.TextField()
    company = models.CharField(max_length=100)
    location = models.CharField(max_length=100)

    created_at = models.DateTimeField(default=timezone.now)  # ✅ FIX

    def __str__(self):
        return self.title
