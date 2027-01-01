# Written by rpte-stubs. Put changes into stubs.toml, not here. 73c0eac7fb78ff60
from collections.abc import Callable

from opensearch_dsl.search import Search

def geolocation_sort(
    field_name: str, argument: str, unit: str, mode: str | None = None, distance_type: str | None = None
) -> Callable[[bool], dict[str, dict[str, list[str] | str]]]: ...
def parse_sort_field(field_value: str) -> tuple[str, bool]: ...
def reverse_order(order_value: str) -> str | None: ...
def eval_field(
    field: Callable[[bool], dict[str, dict[str, str]] | dict[str, dict[str, list[str] | str]]]
    | dict[str, dict[str, str]]
    | str,
    asc: bool,
) -> dict[str, dict[str, str]]: ...
def default_sorter_factory(search: Search, index: str) -> tuple[Search, dict[str, str]]: ...
