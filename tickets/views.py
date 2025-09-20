from rest_framework import viewsets, generics
from rest_framework.response import Response
from .serializers import TicketSerializer
from .models import Ticket, TicketStatus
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