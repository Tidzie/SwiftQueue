from django.db import models

class Patient(models.Model):
    name = models.CharField(max_length=100)
    date_of_birth = models.DateField()
    contact_info = models.CharField(max_length=255, blank=True)

    def __str__(self):
        return self.name

class Queue(models.Model):
    department = models.CharField(max_length=100)
    current_number = models.IntegerField(default=0)

    def __str__(self):
        return f"{self.department} Queue"

class Appointment(models.Model):
    patient = models.ForeignKey(Patient, on_delete=models.CASCADE, related_name='appointments', null=True, blank=True)
    queue = models.ForeignKey(Queue, on_delete=models.CASCADE, related_name='appointments', null=True, blank=True)
    name = models.CharField(max_length=100)
    department = models.CharField(max_length=100)
    urgency = models.CharField(max_length=20)
    appointment_datetime = models.DateTimeField()
    queue_number = models.IntegerField()
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"{self.name} - {self.department} - {self.urgency}"
