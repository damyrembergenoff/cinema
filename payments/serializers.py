from rest_framework import serializers
from .models import Payment, PaymentStatus
from tickets.models import TicketStatus
from rest_framework.exceptions import PermissionDenied

class PaymentCreateSerializer(serializers.ModelSerializer):
    class Meta:
        fields = ["payment_code", "ticket"]
        model = Payment
    
    def create(self, validated_data):
        ticket = validated_data["ticket"]
        validated_data["amount"] = ticket.price
        validated_data["status"] = PaymentStatus.SUCCES
        if ticket.status == TicketStatus.BOUGHT:
             raise PermissionDenied("Ticket is already sold")
        
        ticket.status = TicketStatus.BOUGHT
        ticket.user = self.context["request"].user
        ticket.save()
        return super().create(validated_data)
    
class PaymentSerializer(serializers.ModelSerializer):
    class Meta:
        fields = "__all__"
        model = Payment