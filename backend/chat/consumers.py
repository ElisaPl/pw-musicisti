"""
Consumer WebSocket di prova ("ping"): rimanda indietro ogni messaggio ricevuto.

Serve solo a verificare che WebSocket + Channels funzionino.
La vera chat (conversazioni tra profili) arriverà qui accanto.
"""

from channels.generic.websocket import AsyncJsonWebsocketConsumer


class PingConsumer(AsyncJsonWebsocketConsumer):
    async def connect(self):
        await self.accept()
        await self.send_json({"type": "welcome", "message": "connesso"})

    async def receive_json(self, content, **kwargs):
        await self.send_json({"type": "echo", "message": content})
