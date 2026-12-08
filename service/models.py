from django.db import models

class Vehicle(models.Model):
    owner_name = models.CharField(max_length=100)
    vehicle_number = models.CharField(max_length=20)
    vehicle_model = models.CharField(max_length=50)
    service_type = models.CharField(max_length=100)
    service_cost = models.IntegerField()

    def __str__(self):
        return self.vehicle_number