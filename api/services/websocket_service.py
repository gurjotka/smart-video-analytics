import asyncio
import json

from shared.redis_client import get_redis_client


class WebSocketService:

    def __init__(self):

        self.redis = get_redis_client()

    async def get_live_tracks(self):

        tracks = []

        for key in self.redis.keys("track:*"):

            value = self.redis.get(key)

            if value:

                tracks.append(
                    json.loads(value)
                )

        return tracks

    async def stream(self, websocket):

        while True:

            tracks = await self.get_live_tracks()

            await websocket.send_json(
                tracks
            )

            await asyncio.sleep(1)