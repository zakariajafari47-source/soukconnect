import asyncio
import logging
import os
from contextlib import suppress

from django.core.asgi import get_asgi_application

os.environ.setdefault("DJANGO_SETTINGS_MODULE", "books.settings")
django_app = get_asgi_application()


async def backup_worker():
    from .backups import snapshot

    while True:
        try:
            await asyncio.to_thread(snapshot, True)
        except Exception:
            logging.exception("Daily backup failed")
        await asyncio.sleep(1800)


async def application(scope, receive, send):
    if scope["type"] != "lifespan":
        return await django_app(scope, receive, send)
    await receive()
    task = asyncio.create_task(backup_worker())
    await send({"type": "lifespan.startup.complete"})
    await receive()
    task.cancel()
    with suppress(asyncio.CancelledError):
        await task
    await send({"type": "lifespan.shutdown.complete"})
