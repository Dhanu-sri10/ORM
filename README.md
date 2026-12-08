# Ex02 Django ORM Web Application

## Date:

## AIM

To develop a Django Application to store and retrieve data from a Vehicle Service Database platform using Object Relational Mapping(ORM).

## DESIGN STEPS

### STEP 1:
Clone the problem from GitHub.

### STEP 2:
Create a new app in Django project.

### STEP 3:
Enter the code for admin.py and models.py.

### STEP 4:
Detect changes and create migration files that describe how to modify the database schema.

### STEP 5:
Execute the migration files and update the database schema to match your Django models.

### STEP 6:
Create a superuser with full access rights to all models and data through the admin interface.

### STEP 7:
Apply the migration files of the created app to the database.

### STEP 8:
Execute Django admin using localhost and create details for 10 entries.

## PROGRAM

### models.py

```python
from django.db import models

class Vehicle(models.Model):
    owner_name = models.CharField(max_length=100)
    vehicle_number = models.CharField(max_length=20)
    vehicle_model = models.CharField(max_length=50)
    service_type = models.CharField(max_length=100)
    service_cost = models.IntegerField()

    def __str__(self):
        return self.vehicle_number
```

### admin.py

```python
from django.contrib import admin
from .models import Vehicle

class VehicleAdmin(admin.ModelAdmin):
    list_display = ('owner_name', 'vehicle_number', 'vehicle_model', 'service_type', 'service_cost')

admin.site.register(Vehicle, VehicleAdmin)
```

### Commands

```bash
python manage.py makemigrations
python manage.py migrate
python manage.py createsuperuser
python manage.py runserver
```

## OUTPUT

![Vehicle Service Database](output.png)

## LIVE WEBSITE

[View Vehicle Service Records](https://dhanu-sri10.github.io/ORM/)

The live webpage displays the exported vehicle records.
The Django admin application runs locally.

## RESULT

Thus the program for creating vehicle service Database using ORM has been executed successfully.