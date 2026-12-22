#!/usr/bin/env python3
"""Calculate slice boundaries for paginated data."""
from typing import Tuple


def index_range(page: int, page_size: int) -> Tuple[int, int]:
    """Return the slice boundaries for a one-based page number."""
    start = (page - 1) * page_size
    return start, start + page_size
