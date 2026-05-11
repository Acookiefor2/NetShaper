import asyncio

class Backend:
    def __init__(self, host, port, weight=1):
        self.host = host
        self.port = port
        self.weight = weight
        self.active_connections = 0
        self.is_healthy = True

class LoadBalancer:
    def __init__(self, backends):
        self.backends = backends
        self.current_index = 0

    def get_healthy_backends(self):
        return [b for b in self.backends if b.is_healthy]

    def select_least_connections(self):
        healthy = self.get_healthy_backends()
        if not healthy: return None
        return min(healthy, key=lambda b: b.active_connections)

    def select_weighted_round_robin(self):
        # Simplified WRR logic
        healthy = self.get_healthy_backends()
        if not healthy: return None
        
        # Total weight sum for the current pool
        total_weight = sum(b.weight for b in healthy)
        # Logic to pick based on weight and current_index...
        # For brevity, standard RR:
        backend = healthy[self.current_index % len(healthy)]
        self.current_index += 1
        return backend