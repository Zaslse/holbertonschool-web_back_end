#!/usr/bin/env python3
"""Keep pagination stable when rows are deleted between requests."""
import csv
from typing import Dict, List


class Server:
    """Serve pages from the popular baby names dataset."""

    DATA_FILE = "Popular_Baby_Names.csv"

    def __init__(self) -> None:
        """Initialize the cache before the first request."""
        self.__dataset = None
        self.__indexed_dataset = None

    def dataset(self) -> List[List]:
        """Read the CSV once and cache all rows except the header."""
        if self.__dataset is None:
            with open(self.DATA_FILE, encoding="utf-8", newline="") as file:
                reader = csv.reader(file)
                next(reader, None)
                self.__dataset = list(reader)
        return self.__dataset

    def indexed_dataset(self) -> Dict[int, List]:
        """Cache rows by their original zero-based positions."""
        if self.__indexed_dataset is None:
            self.__indexed_dataset = dict(enumerate(self.dataset()))
        return self.__indexed_dataset

    def get_hyper_index(self, index: int = None, page_size: int = 10) -> Dict:
        """Collect surviving rows and return the next position to query."""
        if index is None:
            index = 0
        limit = len(self.dataset())
        assert isinstance(index, int) and 0 <= index < limit
        assert isinstance(page_size, int) and page_size > 0
        rows = self.indexed_dataset()
        cursor = index
        data = []
        while cursor < limit and len(data) < page_size:
            if cursor in rows:
                data.append(rows[cursor])
            cursor += 1
        return {
            "index": index,
            "next_index": cursor,
            "page_size": len(data),
            "data": data,
        }
