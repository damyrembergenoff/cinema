from django.db import models

# Create your models here.
class PaymentStatus(models.TextChoices):
    PENDING="PENDING", "Pending"
    SUCCES="SUCCES", "Succes"
    FAILED="FAILED", "Failed"

class Payment(models.Model):
    ticket = models.ForeignKey(
        "tickets.Ticket",
        on_delete=models.CASCADE,
        related_name="payments"
    )

    user = models.ForeignKey(
        "users.User",
        on_delete=models.CASCADE,
        related_name="payments"
    )

    amount = models.DecimalField(
        max_digits=10, decimal_places=2
    )

    payment_code = models.CharField()
    status = models.CharField(
        max_length=10,
        choices=PaymentStatus
    )
    created_at = models.DateTimeField(auto_now_add=True)