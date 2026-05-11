# NetShaper: High-Performance Async L7 Proxy & Load Balancer

NetShaper is a lightweight, high-performance Layer 7 reverse proxy and load balancer built entirely from scratch using Python's `asyncio` and low-level socket primitives. It avoids heavy web frameworks to achieve minimal overhead, providing a clean, modular implementation of modern infrastructure patterns.

## Features

*   **Asynchronous Core:** Handles thousands of concurrent TCP connections using non-blocking I/O and the `asyncio` event loop[cite: 2].
*   **Layer 7 Routing:** Intelligent "Path-Based Routing" that inspects HTTP headers to direct traffic (e.g., `/api` vs `/static`)[cite: 2].
*   **Load Balancing Algorithms:**
    *   **Least Connections:** Dynamically routes traffic to the backend with the fewest active requests[cite: 2].
    *   **Weighted Round Robin:** Distributes load based on predefined server capacities[cite: 2].
*   **Active Health Checks:** A background monitoring worker that automatically removes failed nodes and reinstates them upon recovery[cite: 2].
*   **Backpressure Management:** Sophisticated flow control using `drain()` to prevent memory exhaustion[cite: 2].

## Project Structure

```text
netshaper/
├── main.py          # Server entry point and loop initialization[cite: 1, 2]
├── proxy.py         # L7 header parsing and bidirectional forwarding logic[cite: 1, 2]
├── balancer.py      # Load balancing strategy implementations[cite: 1, 2]
├── health.py        # Background health monitoring worker[cite: 1, 2]
└── config.py        # Backend definitions and routing rules[cite: 1, 2]
