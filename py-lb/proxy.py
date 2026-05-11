import asyncio

MAX_BUFFER_SIZE = 16384  # 16KB

async def parse_http_header(reader):
    """Parses the first line of the HTTP request for Path-Based Routing."""
    data = await reader.readuntil(b'\r\n')
    line = data.decode().split()
    if len(line) < 2:
        return None, None, None
    
    method, path = line[0], line[1]
    return method, path, data

async def forward_stream(reader, writer):
    """Forwards data with backpressure handling via drain()."""
    try:
        while True:
            data = await reader.read(MAX_BUFFER_SIZE)
            if not data:
                break
            writer.write(data)
            await writer.drain() # Crucial for backpressure
    except Exception:
        pass
    finally:
        if writer.can_write_eof():
            writer.write_eof()

async def handle_client(client_reader, client_writer, balancer_map):
    # 1. L7 Parsing
    method, path, first_line = await parse_http_header(client_reader)
    if not path:
        client_writer.close()
        return

    # 2. Path-Based Routing
    route = "/api" if path.startswith("/api") else "/static"
    balancer = balancer_map.get(route)
    backend = balancer.select_least_connections()

    if not backend:
        client_writer.write(b"HTTP/1.1 503 Service Unavailable\r\n\r\n")
        await client_writer.drain()
        client_writer.close()
        return

    # 3. Connection to Backend
    backend.active_connections += 1
    try:
        remote_reader, remote_writer = await asyncio.open_connection(
            backend.host, backend.port
        )
        
        # Inject the original first line back into the stream
        assert first_line is not None
        remote_writer.write(first_line)
        
        # 4. Bidirectional Forwarding (Full Duplex)
        await asyncio.gather(
            forward_stream(client_reader, remote_writer),
            forward_stream(remote_reader, client_writer)
        )
    finally:
        backend.active_connections -= 1
        client_writer.close()