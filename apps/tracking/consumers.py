# ============================================================================
# FILE: apps/tracking/consumers.py
# ============================================================================
"""WebSocket consumers for real-time tracking."""
import json
from channels.generic.websocket import AsyncWebsocketConsumer
from channels.db import database_sync_to_async


class TrackingConsumer(AsyncWebsocketConsumer):
    """WebSocket consumer for real-time service tracking."""
    
    async def connect(self):
        """Handle WebSocket connection."""
        self.service_id = self.scope['url_route']['kwargs']['service_id']
        self.room_group_name = f'tracking_{self.service_id}'
        
        # Join room group
        await self.channel_layer.group_add(
            self.room_group_name,
            self.channel_name
        )
        
        await self.accept()
    
    async def disconnect(self, close_code):
        """Handle WebSocket disconnection."""
        # Leave room group
        await self.channel_layer.group_discard(
            self.room_group_name,
            self.channel_name
        )
    
    async def receive(self, text_data):
        """Receive message from WebSocket."""
        data = json.loads(text_data)
        message_type = data.get('type')
        
        if message_type == 'location_update':
            # Broadcast location update to group
            await self.channel_layer.group_send(
                self.room_group_name,
                {
                    'type': 'location_message',
                    'latitude': data.get('latitude'),
                    'longitude': data.get('longitude'),
                    'user_type': data.get('user_type'),
                    'timestamp': data.get('timestamp')
                }
            )
        elif message_type == 'status_update':
            # Broadcast status update to group
            await self.channel_layer.group_send(
                self.room_group_name,
                {
                    'type': 'status_message',
                    'status': data.get('status'),
                    'user_type': data.get('user_type'),
                    'timestamp': data.get('timestamp')
                }
            )
    
    async def location_message(self, event):
        """Send location update to WebSocket."""
        await self.send(text_data=json.dumps({
            'type': 'location_update',
            'latitude': event['latitude'],
            'longitude': event['longitude'],
            'user_type': event['user_type'],
            'timestamp': event['timestamp']
        }))
    
    async def status_message(self, event):
        """Send status update to WebSocket."""
        await self.send(text_data=json.dumps({
            'type': 'status_update',
            'status': event['status'],
            'user_type': event['user_type'],
            'timestamp': event['timestamp']
        }))


class NotificationConsumer(AsyncWebsocketConsumer):
    """WebSocket consumer for real-time notifications."""
    
    async def connect(self):
        """Handle WebSocket connection."""
        self.user = self.scope['user']
        
        if self.user.is_anonymous:
            await self.close()
            return
        
        self.room_group_name = f'notifications_{self.user.id}'
        
        # Join room group
        await self.channel_layer.group_add(
            self.room_group_name,
            self.channel_name
        )
        
        await self.accept()
    
    async def disconnect(self, close_code):
        """Handle WebSocket disconnection."""
        if hasattr(self, 'room_group_name'):
            await self.channel_layer.group_discard(
                self.room_group_name,
                self.channel_name
            )
    
    async def notification_message(self, event):
        """Send notification to WebSocket."""
        await self.send(text_data=json.dumps({
            'type': 'notification',
            'notification': event['notification']
        }))
