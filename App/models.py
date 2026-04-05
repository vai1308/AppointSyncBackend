from django.db import models
from django.contrib.auth.models import User

class Appointment(models.Model):
    user = models.ForeignKey(
        User,
        on_delete=models.CASCADE,
        related_name='appointments',
        null=True,   # so old rows without user don't break
        blank=True
    )
    name = models.CharField(max_length=250)
    purpose = models.CharField(max_length=250)
    description = models.TextField()
    date = models.DateField()
    time = models.TimeField()
    status = models.CharField(max_length=20, default='Pending')  # or remove if you don't use it

    def __str__(self):
        return f"{self.name} ({self.date} {self.time})"
