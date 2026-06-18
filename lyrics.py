import requests
import re
from utils import cache_get, cache_set

class LyricsFetcher:
    def __init__(self):
        self.search_url = "https://lrclib.net/api/search"
        self.headers = {"User-Agent": "nvrm"}

    def fetch(self, title, artist, duration):
        cache_key = f"{artist}-{title}"
        cached = cache_get(cache_key)
        if cached:
            return cached
            
        try:
            params = {"track_name": title, "artist_name": artist}
            response = requests.get(self.search_url, params=params, headers=self.headers, timeout=15)
            
            if response.status_code == 200:
                data = response.json()
                if data and isinstance(data, list):
                    synced_track = next((t for t in data if t.get("syncedLyrics")), None)
                    if synced_track:
                        parsed = self._parse_lrc(synced_track["syncedLyrics"])
                        if parsed:
                            cache_set(cache_key, parsed)
                        return parsed
                        
                    plain_track = next((t for t in data if t.get("plainLyrics")), None)
                    if plain_track:
                        generated = self._generate_times(plain_track["plainLyrics"], duration)
                        if generated:
                            cache_set(cache_key, generated)
                        return generated
            
            return []
        except Exception:
            return []

    def _parse_lrc(self, lrc_text):
        lines = []
        pattern = re.compile(r'\[(\d+):(\d+\.\d+)\](.*)')
        for line in lrc_text.split('\n'):
            match = pattern.match(line)
            if match:
                m, s, text = match.groups()
                time_sec = int(m) * 60 + float(s)
                if text.strip():
                    lines.append({"time": time_sec, "text": text.strip()})
        return lines

    def _generate_times(self, text, duration):
        lines = [line.strip() for line in text.split('\n') if line.strip()]
        if not lines or duration <= 0:
            return []
        interval = duration / len(lines)
        return [{"time": i * interval, "text": line} for i, line in enumerate(lines)]
