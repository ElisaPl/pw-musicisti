import pytest
from channels.testing import WebsocketCommunicator

from config.asgi import application


@pytest.mark.asyncio
@pytest.mark.django_db(transaction=True)
async def test_ping_websocket():
    communicator = WebsocketCommunicator(application, "/ws/ping/")
    connected, _ = await communicator.connect()
    assert connected
    assert (await communicator.receive_json_from())["type"] == "welcome"
    await communicator.send_json_to({"ciao": "mondo"})
    assert (await communicator.receive_json_from()) == {"type": "echo", "message": {"ciao": "mondo"}}
    await communicator.disconnect()
