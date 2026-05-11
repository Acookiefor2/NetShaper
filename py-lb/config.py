# config.py
from balancer import Backend

# Define your backend server pools
API_NODES = [
    Backend(host='127.0.0.1', port=8081, weight=3),
    Backend(host='127.0.0.1', port=8082, weight=1),
]

STATIC_NODES = [
    Backend(host='127.0.0.1', port=8083, weight=1),
    Backend(host='127.0.0.1', port=8084, weight=1),
]

# Path-Based Routing Table
# Mapping path prefixes to their respective Backend lists
ROUTING_TABLE = {
    "/api": API_NODES,
    "/static": STATIC_NODES,
    "/": STATIC_NODES  # Default fallback
}

# Proxy Settings
PROXY_HOST = "0.0.0.0"
PROXY_PORT = 8000
HEALTH_CHECK_INTERVAL = 5  # Seconds between pings