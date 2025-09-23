from django.db import models

# Create your models here.
class TicketStatus(models.TextChoices):
    PENDING = "PENDING", "Pending"
    BOUGHT = "BOUGHT", "Bought"

class Ticket(models.Model):
    session = models.ForeignKey(
        "movies.Session",
        on_delete=models.CASCADE,
        related_name="tickets"
    )

    user = models.ForeignKey(
        "users.User",
        on_delete=models.CASCADE,
        related_name="tickets",
        null=True,
        blank=True
    )

    hall = models.ForeignKey(
        "movies.Hall",
        on_delete=models.CASCADE,
        related_name="tickets",
        null=True
    )

    row = models.IntegerField()
    seat_number = models.IntegerField()
    price = models.IntegerField()

    status = models.CharField(
        max_length=10,
        choices=TicketStatus.choices,
        default=TicketStatus.PENDING
    )

    created_at = models.DateTimeField(auto_now_add=True)

class TicketList:
    def __init__(self, session_id, hall_id, from_row, to_row, seats_of_row, price):
        self.session_id = session_id
        self.hall_id = hall_id
        self.from_row = from_row
        self.to_row = to_row
        self.seats_of_row = seats_of_row
        self.price = price