from django.db import models
from django.contrib.auth.models import User

# Create your models here.

class StudentProfile(models.Model):
    user = models.OneToOneField(User, on_delete=models.CASCADE)
    student_pic = models.ImageField(upload_to='student_pics/', blank=True, null=True)
    age = models.PositiveIntegerField()
    # Course selection will be handled via Enrollment model

    def __str__(self):
        return self.user.get_full_name() or self.user.username

class TrainerProfile(models.Model):
    user = models.OneToOneField(User, on_delete=models.CASCADE)
    trainer_picture = models.ImageField(upload_to='trainer_pics/', blank=True, null=True)
    designation = models.CharField(max_length=100)

    def __str__(self):
        return self.user.get_full_name() or self.user.username

class AdminProfile(models.Model):
    user = models.OneToOneField(User, on_delete=models.CASCADE)

    def __str__(self):
        return self.user.get_full_name() or self.user.username
