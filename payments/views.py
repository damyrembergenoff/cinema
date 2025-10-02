from rest_framework import generics
from .serializers import PaymentSerializer, PaymentCreateSerializer
from users.permissions import IsCustomer, IsAdmin
from .models import Payment
from rest_framework.exceptions import PermissionDenied
from channels.layers import get_channel_layer
from asgiref.sync import async_to_sync

# Create your views here.
class CustomerCreateAPIView(generics.CreateAPIView):
    serializer_class = PaymentCreateSerializer
    permission_classes = [IsCustomer]
    queryset = Payment.objects.all()

    def perform_create(self, serializer):
        payment = serializer.save(user=self.request.user)
    
        channel_layer = get_channel_layer()
        async_to_sync(channel_layer.group_send)(
            "ticket_group",
            {
                "type": "ticket_update",
                "ticket_id": payment.ticket.id,
                "status": payment.ticket.status,
            }
        )
        

class AdminOrCustomerListAPIView(generics.ListAPIView):
    serializer_class = PaymentSerializer
    permission_classes = [IsCustomer | IsAdmin]

    def get_queryset(self):
        if IsCustomer().has_permission(self.request, view=self):
            tickets = Payment.objects.filter(user = self.request.user)
        elif IsAdmin().has_permission(self.request, view=self):
            tickets = Payment.objects.all()
        else:
            raise PermissionDenied("You can't see other users' information")
        return tickets

class AdminOrCustomerDetailAPIView(generics.RetrieveAPIView):
    serializer_class = PaymentSerializer
    permission_classes = [IsCustomer | IsAdmin]
    queryset = Payment.objects.all()

    def get_object(self):
        user = self.request.user
        obj = super().get_object()

        if hasattr(user, "role") and user.role == "customer":
            if obj.user != user:
                raise PermissionDenied("You can't see other users' information")

        return obj        