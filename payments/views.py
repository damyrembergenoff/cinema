from rest_framework import generics
from .serializers import PaymentSerializer
from users.permissions import IsCustomer, IsAdmin
from .models import Payment
from rest_framework.exceptions import PermissionDenied
from tickets.models import Ticket, TicketStatus

# Create your views here.
class CustomerCreateAPIView(generics.CreateAPIView):
    serializer_class = PaymentSerializer
    permission_classes = [IsCustomer]
    queryset = Payment.objects.all()

    def perform_create(self, serializer):
        payment = serializer.save()
        ticket = payment.ticket

        if ticket.Status == TicketStatus.BOUGHT:
            raise PermissionDenied("Ticket is already sold")
        
        ticket.Status = TicketStatus.BOUGHT
        ticket.save()
        

class AdminOrCustomerListAPIView(generics.ListAPIView):
    serializer_class = PaymentSerializer
    permission_classes = [IsCustomer | IsAdmin]

    def get_queryset(self):
        if IsCustomer.has_permission(self.request):
            tickets = Payment.objects.filter(user = self.request.user)
        elif IsAdmin.has_permission(self.request):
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