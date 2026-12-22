"""Pagination helpers for the Younium API."""

from __future__ import annotations

import requests
from singer_sdk.pagination import BasePageNumberPaginator

MAX_PAGE_SIZE = 100


class PlainArrayPaginator(BasePageNumberPaginator):
    """Paginates endpoints that return a plain array.

    These responses have no nextPage link, so a full page is the only sign that there may be more records.
    """

    def __init__(self) -> None:
        """Start at the first page. Younium counts pages from 1."""
        super().__init__(start_value=1)

    def has_more(self, response: requests.Response) -> bool:
        """Check if there may be another page."""
        return len(response.json()) >= MAX_PAGE_SIZE
