from django.contrib import admin
from .models import Vehicle

class VehicleAdmin(admin.ModelAdmin):
    list_display = ('owner_name', 'vehicle_number', 'vehicle_model', 'service_type', 'service_cost')

admin.site.register(Vehicle, VehicleAdmin)