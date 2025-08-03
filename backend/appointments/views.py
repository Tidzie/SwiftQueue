from rest_framework import generics
from .models import Appointment, Patient, Queue
from .serializers import AppointmentSerializer,PatientSerializer,QueueSerializer

class AppointmentListCreateView(generics.ListCreateAPIView):
    queryset = Appointment.objects.all().order_by('-created_at')
    serializer_class = AppointmentSerializer

class PatientListCreateView(generics.ListCreateAPIView):
    queryset = Patient.objects.all().order_by('name')
    serializer_class = PatientSerializer

class QueueListCreateView(generics.ListCreateAPIView):
    queryset = Queue.objects.all().order_by('department')
    serializer_class = QueueSerializer
