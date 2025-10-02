import asyncio
from datetime import datetime
from core.state import tracked_apis, next_due
from services.tracker import fetch_and_track

async def scheduler():
    while True:
        now = datetime.utcnow().timestamp()
        tasks = []
        for name, api in tracked_apis.items():
            due = next_due.get(name, 0)
            if now >= due:
                tasks.append(fetch_and_track(api))
                next_due[name] = now + api.interval
        if tasks:
            await asyncio.gather(*tasks)
        await asyncio.sleep(1)
