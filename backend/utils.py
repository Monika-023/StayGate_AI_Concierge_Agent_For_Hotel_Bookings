import logging
import uuid


logger = logging.getLogger("hotel_backend")


def make_id(prefix: str) -> str:
    return prefix + uuid.uuid4().hex[:8].upper()
