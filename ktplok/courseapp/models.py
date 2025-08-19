from django.db import models

# Create your models here.

class Course(models.Model):
    LTV = 'LTV'
    HTV = 'HTV'
    COURSE_TYPE_CHOICES = [
        (LTV, 'Light Transport Vehicle'),
        (HTV, 'Heavy Transport Vehicle'),
    ]

    CAR = 'Car'
    MOTORBIKE = 'Motorbike'
    BUS = 'Bus'
    JEEP = 'Jeep'
    VEHICLE_TYPE_CHOICES = [
        (CAR, 'Car'),
        (MOTORBIKE, 'Motorbike'),
        (BUS, 'Bus'),
        (JEEP, 'Jeep'),
    ]

    name = models.CharField(max_length=3, choices=COURSE_TYPE_CHOICES)
    vehicle_type = models.CharField(max_length=10, choices=VEHICLE_TYPE_CHOICES)

    def __str__(self):
        return f"{self.get_name_display()} - {self.get_vehicle_type_display()}"
