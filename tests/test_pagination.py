"""Tests pagination of endpoints that return a plain array."""

import json

import requests

from tap_younium.pagination import MAX_PAGE_SIZE, PlainArrayPaginator


def response_with(count: int) -> requests.Response:
    response = requests.Response()
    response._content = json.dumps([{"id": i} for i in range(count)]).encode()
    return response


def test_starts_at_first_page():
    assert PlainArrayPaginator().current_value == 1


def test_full_page_continues_with_next_page():
    paginator = PlainArrayPaginator()
    full_page = response_with(MAX_PAGE_SIZE)
    paginator.advance(full_page)
    assert not paginator.finished
    assert paginator.current_value == 2


def test_partial_page_is_the_last():
    paginator = PlainArrayPaginator()
    partial_page = response_with(MAX_PAGE_SIZE - 1)
    paginator.advance(partial_page)
    assert paginator.finished


def test_empty_page_is_the_last():
    paginator = PlainArrayPaginator()
    empty_page = response_with(0)
    paginator.advance(empty_page)
    assert paginator.finished
