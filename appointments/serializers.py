from rest_framework import serializers
from .models import Service, Appointment
from django.contrib.auth.models import User


class ServiceSerializer(serializers.ModelSerializer):
    """Serializer for the Service model."""

    class Meta:
        model = Service
        fields = ['id', 'name', 'description', 'price', 'duration']


class AppointmentSerializer(serializers.ModelSerializer):
    """Serializer for the Appointment model."""
    # Display the username instead of just the user ID for better readability
    customer_username = serializers.CharField(source='customer.username', read_only=True)
    barber_username = serializers.CharField(source='barber.username', read_only=True, allow_null=True)
    service_name = serializers.CharField(source='service.name', read_only=True)

    class Meta:
        model = Appointment
        fields = [
            'id',
            'customer',
            'customer_username',
            'barber',
            'barber_username',
            'service',
            'service_name',
            'date_and_time',
            'status',
            'created_at'
        ]
        # Make customer, barber, and service writeable using their ID, but still show details when reading
        extra_kwargs = {
            'customer': {'write_only': True},
            'barber': {'write_only': True},
            'service': {'write_only': True},
        }
