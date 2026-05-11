import asyncio
import config
from proxy import handle_client
from balancer import LoadBalancer
from health import health_check_worker

async def main():
    # Initialize Balancers based on config
    # We create a mapping of path -> LoadBalancer instance
    balancer_map = {
        path: LoadBalancer(backends) 
        for path, backends in config.ROUTING_TABLE.items()
    }

    # Collect all unique backends for the health checker
    all_backends = set()
    for backends in config.ROUTING_TABLE.values():
        all_backends.update(backends)

    # Start the background health check worker
    asyncio.create_task(health_check_worker(list(all_backends), config.HEALTH_CHECK_INTERVAL))

    # Start the TCP Server
    server = await asyncio.start_server(
        lambda r, w: handle_client(r, w, balancer_map),
        config.PROXY_HOST, 
        config.PROXY_PORT
    )

    print(f"🚀 L7 Proxy listening on {config.PROXY_HOST}:{config.PROXY_PORT}")
    
    async with server:
        await server.serve_forever()

if __name__ == "__main__":
    try:
        asyncio.run(main())
    except KeyboardInterrupt:
        print("\nStopping Proxy...")