#!/usr/bin/env python3
"""Paginate the popular baby names dataset by page number."""
import csv
import math
from typing import Dict, List, Tuple


def index_range(page: int, page_size: int) -> Tuple[int, int]:
    """Return the slice boundaries for a one-based page number."""
    start = (page - 1) * page_size
    return start, start + page_size


class Server:
    """Serve pages from the popular baby names dataset."""

    DATA_FILE = "Popular_Baby_Names.csv"

    def __init__(self) -> None:
        """Initialize the cache before the first request."""
        self.__dataset = None

    def dataset(self) -> List[List]:
        """Read the CSV once and cache all rows except the header."""
        if self.__dataset is None:
            with open(self.DATA_FILE, encoding="utf-8", newline="") as file:
                reader = csv.reader(file)
                next(reader, None)
                self.__dataset = list(reader)
        return self.__dataset

    def get_page(self, page: int = 1, page_size: int = 10) -> List[List]:
        """Return the requested rows or an empty list beyond the end."""
        assert isinstance(page, int) and not isinstance(page, bool)
        assert page > 0
        assert isinstance(page_size, int) and not isinstance(page_size, bool)
        assert page_size > 0
        start, end = index_range(page, page_size)
        return self.dataset()[start:end]

    def get_hyper(self, page: int = 1, page_size: int = 10) -> Dict:
        """Return a page with its size, navigation links and page count."""
        data = self.get_page(page, page_size)
        total = math.ceil(len(self.dataset()) / page_size)
        return {
            "page_size": len(data),
            "page": page,
            "data": data,
            "next_page": page + 1 if page < total else None,
            "prev_page": page - 1 if page > 1 else None,
            "total_pages": total,
        }
