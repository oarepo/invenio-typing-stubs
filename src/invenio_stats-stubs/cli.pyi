# Written by rpte-stubs. Put changes into stubs.toml, not here. 920132b69f120e9e
from collections.abc import Callable
from datetime import datetime

import click
from click.core import Argument, Context, Option
from flask.cli import with_appcontext
from werkzeug.local import LocalProxy

from .proxies import current_stats as current_stats
from .tasks import aggregate_events as aggregate_events, process_events as process_events

def lazy_result(
    f: Callable[[Context, Argument, tuple[str, ...]], tuple[str, ...]],
) -> Callable[[Context, Argument, tuple[str, ...]], LocalProxy[tuple[str, ...]]]: ...
def _parse_date(ctx: Context, param: Option, value: str | None) -> datetime | None: ...
def _validate_event_type(ctx: Context, param: Argument, value: tuple[str, ...]) -> tuple[str, ...]: ...
def _validate_aggregation_type(ctx: Context, param: Argument, value: tuple[str, ...]) -> tuple[str, ...]: ...

aggr_arg: Callable[[Callable[..., None]], Callable[..., None]]

@click.group()
def stats() -> None: ...
@stats.group()
def events() -> None: ...
@events.command("process")
@click.argument("event-types", nargs=-1, callback=_validate_event_type)
@click.option("--eager", "-e", is_flag=True)
@with_appcontext
def _events_process(event_types: LocalProxy[tuple[str, ...]] | None = None, eager: bool = False) -> None: ...
@stats.group()
def aggregations() -> None: ...
@aggregations.command("process")
@click.option("--start-date", callback=_parse_date)
@click.option("--end-date", callback=_parse_date)
@click.option("--update-bookmark", "-b", is_flag=True)
@click.option("--eager", "-e", is_flag=True)
@with_appcontext
def _aggregations_process(
    aggregation_types: LocalProxy[tuple[str, ...]] | None = None,
    start_date: datetime | None = None,
    end_date: datetime | None = None,
    update_bookmark: bool = False,
    eager: bool = False,
) -> None: ...
@aggregations.command("delete")
@click.option("--start-date", callback=_parse_date)
@click.option("--end-date", callback=_parse_date)
@click.confirmation_option(prompt="Are you sure you want to delete aggregations?")
@with_appcontext
def _aggregations_delete(
    aggregation_types: LocalProxy[tuple[str, ...]] | None = None,
    start_date: datetime | None = None,
    end_date: datetime | None = None,
) -> None: ...
@aggregations.command("list-bookmarks")
@click.option("--start-date", callback=_parse_date)
@click.option("--end-date", callback=_parse_date)
@click.option("--limit", "-n", default=5)
@with_appcontext
def _aggregations_list_bookmarks(
    aggregation_types: LocalProxy[tuple[str, ...]] | None = None,
    start_date: datetime | None = None,
    end_date: datetime | None = None,
    limit: int | None = None,
) -> None: ...
