import time
from collections import defaultdict, deque
from typing import Deque

_store: dict[str, Deque[float]] = defaultdict(deque)
_WINDOW = 3600


def check_rate_limit(client_ip: str, limit: int) -> bool:
    """Return True if request is allowed."""
    now = time.time()
    q = _store[client_ip]
    while q and q[0] < now - _WINDOW:
        q.popleft()
    if len(q) >= limit:
        return False
    q.append(now)
    return True
