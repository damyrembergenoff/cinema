import json
from channels.generic.websocket import AsyncWebsocketConsumer

class TicketConsumer(AsyncWebsocketConsumer):
    async def connect(self):
        await self.channel_layer.group_add("ticket_group", self.channel_name)
        await self.accept()
        
    async def disconnect(self, close_code):
        await self.channel_layer.group_discard("ticket_group", self.channel_name)

    async def receive(self, text_data):
        pass

    async def ticket_update(self, event):
        await self.send(text_data=json.dumps({
            "ticket_id": event["ticket_id"],
            "status": event["status"],
        }))