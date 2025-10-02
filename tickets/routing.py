from django.urls import re_path
from .consumers import TicketConsumer

websocket_patterns = [
    re_path(r"ws/tickets/$", TicketConsumer.as_asgi()),
]