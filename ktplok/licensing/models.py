from django.db import models
from users.models import StudentProfile, TrainerProfile, AdminProfile
from courseapp.models import Course

# Create your models here.

class Enrollment(models.Model):
    student = models.ForeignKey(StudentProfile, on_delete=models.CASCADE)
    course = models.ForeignKey(Course, on_delete=models.CASCADE)
    trainer = models.ForeignKey(TrainerProfile, on_delete=models.SET_NULL, null=True, blank=True)
    status = models.CharField(max_length=50, default='pending')

    def __str__(self):
        return f"{self.student} enrolled in {self.course}"

class Marks(models.Model):
    enrollment = models.OneToOneField(Enrollment, on_delete=models.CASCADE)
    marks = models.PositiveIntegerField()
    recommended = models.BooleanField(default=False)
    reviewed_by_trainer = models.BooleanField(default=False)

    def __str__(self):
        return f"Marks for {self.enrollment}: {self.marks}"

class Approval(models.Model):
    enrollment = models.OneToOneField(Enrollment, on_delete=models.CASCADE)
    approved_by_admin = models.BooleanField(default=False)
    result_image = models.ImageField(upload_to='result_images/', blank=True, null=True)
    approved_by = models.ForeignKey(AdminProfile, on_delete=models.SET_NULL, null=True, blank=True)

    def __str__(self):
        return f"Approval for {self.enrollment}: {'Approved' if self.approved_by_admin else 'Pending'}"
