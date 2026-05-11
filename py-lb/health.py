import asyncio

async def health_check_worker(backends, interval=5):
    while True:
        for backend in backends:
            try:
                # Attempt a low-level TCP handshake
                _, writer = await asyncio.wait_for(
                    asyncio.open_connection(backend.host, backend.port), 
                    timeout=2
                )
                backend.is_healthy = True
                writer.close()
                await writer.wait_closed()
            except:
                backend.is_healthy = False
        await asyncio.sleep(interval)