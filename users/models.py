from django.contrib.auth.models import AbstractUser
from django.db import models

class User(AbstractUser):
    """
    Custom user model for the PG Management System.
    This model extends the default Django user and adds a `role` field
    to distinguish between different types of users (e.g., Admin, Tenant).
    """
    class Role(models.TextChoices):
        ADMIN = 'ADMIN', 'Admin'
        TENANT = 'TENANT', 'Tenant'
        STAFF = 'STAFF', 'Staff'

    role = models.CharField(
        max_length=50,
        choices=Role.choices,
        default=Role.TENANT,
        help_text="The role of the user, which determines their permissions."
    )
