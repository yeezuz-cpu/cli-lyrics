from winsdk.windows.media.control import GlobalSystemMediaTransportControlsSessionManager
from datetime import datetime, timezone

class MediaDetector:
    def __init__(self):
        self.manager_class = GlobalSystemMediaTransportControlsSessionManager
        self.manager = None
            
    async def get_current_media(self):
        if not self.manager:
            self.manager = await self.manager_class.request_async()
            
        session = self.manager.get_current_session()
        if not session:
            return None
            
        info = await session.try_get_media_properties_async()
        timeline = session.get_timeline_properties()
        playback_info = session.get_playback_info()
        
        status = "playing" if playback_info.playback_status == 4 else "paused"
        
        position = 0.0
        duration = 0.0
        if timeline:
            position = timeline.position.total_seconds()
            duration = timeline.end_time.total_seconds()
            
            if status == "playing" and timeline.last_updated_time:
                now = datetime.now(timezone.utc)
                diff = (now - timeline.last_updated_time).total_seconds()
                position += diff
                
            if position > duration:
                position = duration
                
        return {
            "title": info.title,
            "artist": info.artist,
            "state": status,
            "position": position,
            "duration": duration
        }
