from contextlib import contextmanager
from threading import Lock

# Bounded process-local striped locks; database uniqueness remains the final guard.
_locks = tuple(Lock() for _ in range(64))

@contextmanager
def assessment_gate(key):
    lock = _locks[hash(key) % len(_locks)]
    acquired = lock.acquire(blocking=False)
    try:
        yield acquired
    finally:
        if acquired:
            lock.release()
