from django.urls import path, include
from rest_framework.routers import DefaultRouter
from .views import TicketViewSet, TicketListAPIView, TicketRetrieveAPIView, TicketUserAPIView, CreateListOfTicketsView
router = DefaultRouter()
router.register(r'tickets/admin', viewset=TicketViewSet, basename='ticket')
router.register(r'tickets/customer', viewset=TicketUserAPIView, basename='ticket-customer')

urlpatterns = [
    path('', include(router.urls)),
    path('tickets/user', TicketListAPIView.as_view(), name="ticket-user-list"),
    path('tickets/user/<int:pk>', TicketRetrieveAPIView.as_view(), name="ticket-user-detail"),
    path('', include(router.urls)),
    path('ticketlist/admin', CreateListOfTicketsView.as_view(), name="ticket-list")
]