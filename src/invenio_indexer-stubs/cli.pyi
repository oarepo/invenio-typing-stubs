# Written by rpte-stubs. Put changes into stubs.toml, not here. 3716509570af46b5
from collections.abc import Callable
from typing import Any

import click
from click.core import Context, Group, Option
from flask.cli import with_appcontext
from invenio_pidstore.models import PersistentIdentifier as PersistentIdentifier, PIDStatus as PIDStatus
from invenio_search.cli import index as index
from kombu.entity import Queue

from .api import RecordIndexer as RecordIndexer
from .proxies import current_indexer_registry as current_indexer_registry
from .tasks import process_bulk_queue as process_bulk_queue

def abort_if_false(ctx: Context, param: Option, value: bool) -> None: ...
def resultcallback(group: Group) -> Callable[[Callable[..., Any]], Callable[..., Any]]: ...
@index.command()
@click.option("--delayed", "-d", is_flag=True, help="Run indexing in background.")
@click.option("--concurrency", "-c", default=1, type=int, help="Number of concurrent indexing tasks to start.")
@click.option("--queue", "-q", type=str, help="Name of the celery queue used to put the tasks into.")
@click.option("--version-type", help="The search engine version type to use.")
@click.option(
    "--raise-on-error/--skip-errors",
    default=True,
    help="Controls if the search engine bulk indexing errors raise an exception.",
)
@click.option("--chunk_size", default=500, type=int, help="Number of documents to send per batch.")
@with_appcontext
def run(
    delayed: bool,
    concurrency: int,
    chunk_size: int,
    version_type: str | None = None,
    queue: str | None = None,
    raise_on_error: bool = True,
) -> None: ...
@index.command()
@click.option(
    "--yes-i-know",
    is_flag=True,
    callback=abort_if_false,
    expose_value=False,
    prompt="Do you really want to reindex all records?",
)
@click.option("-t", "--pid-type", multiple=True, required=True)
@with_appcontext
def reindex(pid_type: tuple[str]) -> None: ...
@index.group(chain=True)
@click.option("-q", "--queue", "indexer_ids", multiple=True)
@click.option("-a", "--all-queues", is_flag=True)
def queue(indexer_ids: tuple[str, ...] = ..., all_queues: bool = False) -> None: ...
@with_appcontext
def process_actions(
    actions: list[Callable[[Queue], Queue]], indexer_ids: tuple[str, ...] = ..., all_queues: bool = False
) -> None: ...
@queue.command("init")
def init_queue() -> Callable[[Queue], Queue]: ...
@queue.command("purge")
def purge_queue() -> Callable[[Queue], Queue]: ...
@queue.command("delete")
def delete_queue() -> Callable[[Queue], Queue]: ...
