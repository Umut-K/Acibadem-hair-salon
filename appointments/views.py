from rest_framework import viewsets, permissions
from .models import Service, Appointment
from .serializers import ServiceSerializer, AppointmentSerializer

class ServiceViewSet(viewsets.ModelViewSet):
    """
    API endpoint that allows services to be viewed or edited.
    """
    queryset = Service.objects.all().order_by('name')
    serializer_class = ServiceSerializer
    # You can set permissions here, e.g., IsAdminUser to only allow admins to edit services
    permission_classes = [permissions.AllowAny] # For now, allow anyone

class AppointmentViewSet(viewsets.ModelViewSet):
    """
    API endpoint that allows appointments to be viewed or edited.
    """
    queryset = Appointment.objects.all()
    serializer_class = AppointmentSerializer
    # A user should only see their own appointments. We will add this logic later.
    permission_classes = [permissions.AllowAny] # For now, allow anyone
