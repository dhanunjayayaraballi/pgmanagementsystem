from django.contrib import admin

from .models import Bed, Room


class BedInline(admin.TabularInline):
    """
    Allows editing Beds directly within the Room admin page.
    """
    model = Bed
    extra = 1  # Provides one extra blank bed form for easy adding.
    raw_id_fields = ('tenant',) # Use a raw_id_widget for performance with many tenants


@admin.register(Room)
class RoomAdmin(admin.ModelAdmin):
    """
    Admin interface options for the Room model.
    """
    inlines = [BedInline]
    list_display = ('room_number', 'room_type', 'rent_amount')
    list_filter = ('room_type',)
    search_fields = ('room_number',)


@admin.register(Bed)
class BedAdmin(admin.ModelAdmin):
    """
    Admin interface options for the Bed model.
    """
    list_display = ('__str__', 'room', 'bed_number', 'tenant')
    list_filter = ('room__room_type', 'tenant')
    search_fields = ('room__room_number', 'bed_number', 'tenant__user__username')
    raw_id_fields = ('tenant',)
