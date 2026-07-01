from django.contrib.auth.models import AbstractUser
from django.db import models


class User(AbstractUser):
    license_number = models.CharField(max_length=50, unique=True, null=True, blank=True)
    license_issue_date = models.DateField(null=True, blank=True)
    license_expiry_date = models.DateField(null=True, blank=True)