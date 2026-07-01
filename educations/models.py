from django.db import models
from django.conf import settings


User = settings.AUTH_USER_MODEL


class Education(models.Model):
    title = models.CharField(max_length=255)
    description = models.TextField()
    date = models.DateField()
    points = models.IntegerField()

    def __str__(self):
        return self.title


class UserEducation(models.Model):
    user = models.ForeignKey(User, on_delete=models.CASCADE)
    education = models.ForeignKey(Education, on_delete=models.CASCADE)
    applied_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"{self.user} - {self.education}"