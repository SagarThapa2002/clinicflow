import time
import logging
from contextlib import contextmanager
import functools

logger = logging.getLogger(__name__)

@contextmanager
def timer(label: str):
    start = time.perf_counter()
    try:
        yield
    finally:
        elapsed = time.perf_counter() - start
        logger.info("%s took %.1fms", label, elapsed * 1000)


def log_calls(func):
    """Log each call to the decorated function (name only, no arugments). """
    @functools.wraps(func)
    def wrapper(*args, **kwargs):
        logger.debug("Calling %s", func.__name__)
        result = func(*args, **kwargs)
        return result 
    return wrapper