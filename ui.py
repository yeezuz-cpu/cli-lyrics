from rich.live import Live
from rich.console import Console
from rich.text import Text
from rich.console import Group

class CLIUI:
    def __init__(self):
        self.console = Console()
        self.live = None

    def start(self):
        self.live = Live(refresh_per_second=60, screen=True)
        self.live.start()

    def stop(self):
        if self.live:
            self.live.stop()

    def _format_time(self, seconds):
        m, s = divmod(int(seconds), 60)
        return f"{m}:{s:02d}"

    def update(self, media, lyrics):
        if not media:
            self.live.update(Text("No media playing...", style="dim"))
            return
        
        title = media.get('title', 'Unknown')
        artist = media.get('artist', 'Unknown')
        position = media.get('position', 0)
        duration = media.get('duration', 0)

        header = Text(f" {title} ", style="bold")
        header.append(f"by {artist}", style="dim")

        lyrics_text = Text()
        if not lyrics:
            lyrics_text.append("\n  (No lyrics found)\n", style="dim")
        else:
            current_idx = -1
            for i, line in enumerate(lyrics):
                if line['time'] <= position:
                    current_idx = i
                else:
                    break
            
            start_idx = max(0, current_idx - 5)
            end_idx = min(len(lyrics), current_idx + 6)
            
            lyrics_text.append("\n")
            for i in range(start_idx, end_idx):
                line_text = "  " + lyrics[i]['text']
                if i < current_idx:
                    lyrics_text.append(line_text + "\n", style="dim")
                elif i == current_idx:
                    lyrics_text.append(line_text + "\n", style="bold red")
                else:
                    lyrics_text.append(line_text + "\n", style="white")

        time_str = f"{self._format_time(position)} / {self._format_time(duration)}"
        
        bar_width = 40
        if duration > 0:
            filled = int((position / duration) * bar_width)
            filled = max(0, min(bar_width, filled))
        else:
            filled = 0
            
        bar = "━" * filled + "·" * (bar_width - filled)
        
        footer = Text(f"\n {time_str}  {bar}", style="dim")

        content = Group(header, lyrics_text, footer)
        self.live.update(content)
