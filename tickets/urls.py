from django.urls import path, include
from rest_framework.routers import DefaultRouter
from .views import TicketViewSet, TicketListAPIView, TicketRetrieveAPIView, TicketUserAPIView, CreateListOfTicketsView, TicketListAPIView2
from .views_purchase import ticket_purchase_view
router = DefaultRouter()
router.register(r'tickets/admin', viewset=TicketViewSet, basename='ticket')
router.register(r'tickets/customer', viewset=TicketUserAPIView, basename='ticket-customer')

urlpatterns = [
    path('', include(router.urls)),
    path('tickets/user', TicketListAPIView.as_view(), name="ticket-user-list"),
    path('tickets/user2', TicketListAPIView2.as_view(), name="ticket-user-list2"),
    path('tickets/user/<int:pk>', TicketRetrieveAPIView.as_view(), name="ticket-user-detail"),
    path('', include(router.urls)),
    path('ticketlist/admin', CreateListOfTicketsView.as_view(), name="ticket-list"),
    path('tickets/<int:ticket_id>/purchase/', view=ticket_purchase_view, name="ticket_purchase"),
]