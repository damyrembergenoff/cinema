from rest_framework import viewsets, generics
from rest_framework.response import Response
from .serializers import TicketSerializer, TicketListSerializer
from .models import Ticket, TicketStatus, TicketList
from users.permissions import IsAdmin, IsCustomer
from rest_framework.permissions import AllowAny
from django.shortcuts import get_object_or_404

# Create your views here.
class TicketViewSet(viewsets.ModelViewSet):
    serializer_class = TicketSerializer
    queryset = Ticket.objects.all()
    permission_classes = [IsAdmin]

class TicketListAPIView(generics.ListAPIView):
    serializer_class = TicketSerializer
    permission_classes = [AllowAny,]

    def get_queryset(self):
        return Ticket.objects.filter(status = TicketStatus.PENDING)

class TicketListAPIView2(generics.ListAPIView):
    serializer_class = TicketSerializer
    queryset = Ticket.objects.all()
    permission_classes = [AllowAny,]

class TicketRetrieveAPIView(generics.RetrieveAPIView):
    serializer_class = TicketSerializer
    permission_classes = [AllowAny,]

    def get_queryset(self):
        return Ticket.objects.filter(status = TicketStatus.PENDING)
    
class TicketUserAPIView(viewsets.ViewSet):
    serializer_class = TicketSerializer

    def list(self, request):
        tickets = Ticket.objects.filter(user=request.user)
        serializer = self.serializer_class(tickets, many = True)
        return Response(serializer.data)
    
    def retrieve(self, request, pk=None):
        ticket = get_object_or_404(Ticket, pk = pk, user = request.user)
        serializer = self.serializer_class(ticket)
        return Response(serializer.data)
    
    def get_permissions(self):
        if self.action in ['list', 'retrieve']:
            permission_classes = [IsCustomer]
        else:
            permission_classes = [IsAdmin]
        
        return [permission() for permission in permission_classes]
    
class CreateListOfTicketsView(generics.GenericAPIView):
    permission_classes = [IsAdmin]
    serializer_class = TicketListSerializer

    def post(self, request):
        serializer = TicketListSerializer(data=request.data)
        serializer.is_valid(raise_exception=True)
        
        ticket_request = TicketList(**serializer.validated_data)

        tickets = []
        for i in range(ticket_request.from_row, ticket_request.to_row + 1, 1):
            for j in range(1, ticket_request.seats_of_row + 1, 1):
                tickets.append(
                    Ticket(
                        session_id = ticket_request.session_id,
                        hall_id = ticket_request.hall_id,
                        row = i,
                        seat_number = j,
                        price = ticket_request.price
                    )
                )
        
        Ticket.objects.bulk_create(tickets)
        return Response({"created": len(tickets)}, status=201)