from django.conf import settings
from django.db import models


class Tenant(models.Model):
    """
    Represents a tenant in the PG.
    This model is linked to a User account and stores tenant-specific
    details like ID proof and contact number.
    """
    user = models.OneToOneField(
        settings.AUTH_USER_MODEL,
        on_delete=models.CASCADE,
        related_name='tenant_profile',
        help_text="The user account associated with this tenant."
    )
    id_proof = models.FileField(
        upload_to='id_proofs/',
        help_text="A scanned copy of the tenant's ID proof."
    )
    phone_number = models.CharField(
        max_length=15,
        blank=True,
        help_text="The contact phone number of the tenant."
    )

    def __str__(self):
        """
        Returns the full name of the user associated with the tenant,
        or their username if the full name is not set.
        """
        return self.user.get_full_name() or self.user.username
