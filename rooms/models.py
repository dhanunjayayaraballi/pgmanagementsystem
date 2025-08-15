from django.db import models


class Room(models.Model):
    """
    Represents a room in the PG.
    Each room has a unique number, a type (e.g., single, shared),
    and an associated rent amount.
    """
    class RoomType(models.TextChoices):
        SINGLE = 'SINGLE', 'Single Seater'
        TWO_SHARING = 'TWO', 'Two Seater'
        THREE_SHARING = 'THREE', 'Three Seater'

    room_number = models.CharField(
        max_length=10,
        unique=True,
        help_text="A unique number identifying the room (e.g., '101', 'G-02')."
    )
    room_type = models.CharField(
        max_length=10,
        choices=RoomType.choices,
        help_text="The type of the room based on its capacity."
    )
    rent_amount = models.DecimalField(
        max_digits=8,
        decimal_places=2,
        help_text="The monthly rent amount for this room."
    )

    def __str__(self):
        return f"Room {self.room_number}"


class Bed(models.Model):
    """
    Represents a single bed within a room.
    Each bed is linked to a room and can be occupied by one tenant.
    """
    room = models.ForeignKey(
        Room,
        on_delete=models.CASCADE,
        related_name='beds',
        help_text="The room this bed belongs to."
    )
    bed_number = models.CharField(
        max_length=10,
        help_text="A number or letter identifying the bed within the room (e.g., 'A', '1')."
    )
    tenant = models.OneToOneField(
        'tenants.Tenant',
        on_delete=models.SET_NULL,
        null=True,
        blank=True,
        related_name='bed',
        help_text="The tenant currently occupying this bed. Null if vacant."
    )

    class Meta:
        # Ensures that each bed number is unique within a given room.
        unique_together = ('room', 'bed_number')

    def __str__(self):
        status = "Vacant"
        if self.tenant:
            status = f"Occupied by {self.tenant}"
        return f"Bed {self.bed_number} (Room {self.room.room_number}) - {status}"
