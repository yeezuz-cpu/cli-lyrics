import asyncio
from detector import MediaDetector
from sync import SyncEngine
from ui import CLIUI

async def main():
    detector = MediaDetector()
    ui = CLIUI()
    engine = SyncEngine(detector, ui)
    await engine.run()

if __name__ == "__main__":
    asyncio.run(main())
