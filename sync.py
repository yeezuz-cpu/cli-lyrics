import asyncio
from lyrics import LyricsFetcher

class SyncEngine:
    def __init__(self, detector, ui):
        self.detector = detector
        self.ui = ui
        self.fetcher = LyricsFetcher()
        self.current_track = None
        self.lyrics = []
        self._fetch_task = None

    async def run(self):
        self.ui.start()
        try:
            while True:
                media = await self.detector.get_current_media()
                if media:
                    track_id = f"{media['artist']}-{media['title']}"
                    if track_id != self.current_track:
                        self.current_track = track_id
                        self.lyrics = []
                        
                        if self._fetch_task and not self._fetch_task.done():
                            self._fetch_task.cancel()
                            
                        self._fetch_task = asyncio.create_task(self._fetch_lyrics(media))
                        
                    self.ui.update(media, self.lyrics)
                else:
                    self.ui.update(None, [])
                await asyncio.sleep(0.016)
        finally:
            self.ui.stop()

    async def _fetch_lyrics(self, media):
        try:
            lyrics = await asyncio.to_thread(
                self.fetcher.fetch, media['title'], media['artist'], media['duration']
            )
            self.lyrics = lyrics
        except Exception:
            self.lyrics = []
