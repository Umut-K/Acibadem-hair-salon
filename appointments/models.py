from django.db import models
from django.conf import settings  # Used to link to the default User model

# A best practice is to reference the User model this way.
# In the future, you might want a custom user model for customers vs. staff.
User = settings.AUTH_USER_MODEL


class Service(models.Model):
    """Represents a service offered by the hair salon."""
    name = models.CharField(max_length=100, help_text="Name of the service (e.g., Men's Haircut)")
    description = models.TextField(blank=True, help_text="A brief description of the service.")
    price = models.DecimalField(max_digits=6, decimal_places=2, help_text="Price of the service.")
    duration = models.PositiveIntegerField(help_text="Duration of the service in minutes.")

    def __str__(self):
        return f"{self.name} - {self.duration} mins"


class Appointment(models.Model):
    """Represents a single appointment booking."""

    class AppointmentStatus(models.TextChoices):
        SCHEDULED = 'SCH', 'Scheduled'
        COMPLETED = 'CMP', 'Completed'
        CANCELLED = 'CNL', 'Cancelled'

    customer = models.ForeignKey(User, on_delete=models.CASCADE, related_name='appointments_as_customer')
    barber = models.ForeignKey(User, on_delete=models.SET_NULL, null=True, blank=True,
                               related_name='appointments_as_barber', help_text="The staff member assigned.")
    service = models.ForeignKey(Service, on_delete=models.PROTECT, related_name='appointments')
    date_and_time = models.DateTimeField(help_text="The scheduled date and time of the appointment.")
    status = models.CharField(
        max_length=3,
        choices=AppointmentStatus.choices,
        default=AppointmentStatus.SCHEDULED,
    )
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"Appointment for {self.customer.username} with {self.barber.username} on {self.date_and_time.strftime('%Y-%m-%d %H:%M')}"

    class Meta:
        ordering = ['-date_and_time']  # Show newest appointments first by default

