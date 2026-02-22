import time
from collections import defaultdict
from typing import Dict, Tuple

class RateLimiter:
    def __init__(self, max_requests: int = 5, window_seconds: int = 60):
        self.max_requests = max_requests
        self.window_seconds = window_seconds
        self.requests: Dict[str, list] = defaultdict(list)
        
    def is_rate_limited(self, key: str) -> bool:
        now = time.time()
        key_requests = self.requests[key]
        
        # Limpiar requests antiguos
        key_requests = [req for req in key_requests 
                       if now - req < self.window_seconds]
        self.requests[key] = key_requests
        
        # Verificar límite
        if len(key_requests) >= self.max_requests:
            return True
            
        # Registrar nuevo request
        key_requests.append(now)
        return False