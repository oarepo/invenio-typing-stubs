# Written by rpte-stubs. Put changes into stubs.toml, not here. 61deda4162578d54
from typing import Any

import click
from flask.cli import with_appcontext
from invenio_access.permissions import system_identity as system_identity
from invenio_pidstore.errors import PIDDeletedError as PIDDeletedError, PIDDoesNotExistError as PIDDoesNotExistError

from .datastreams import DataStreamFactory as DataStreamFactory
from .factories import get_vocabulary_config as get_vocabulary_config

@click.group()
def vocabularies() -> None: ...
def _process_vocab(config: dict[str, list[dict[str, Any]]], num_samples: int | None = None) -> tuple[int, int, int]: ...
def _output_process(vocabulary: str, op: str, success: int, errored: int, filtered: int) -> None: ...
@vocabularies.command(name="import")
@click.option("-v", "--vocabulary", type=click.STRING, required=True)
@click.option("-f", "--filepath", type=click.STRING)
@click.option("-o", "--origin", type=click.STRING)
@click.option("-n", "--num-samples", type=click.INT)
@with_appcontext
def import_vocab(
    vocabulary: str, filepath: str | None = None, origin: str | None = None, num_samples: int | None = None
) -> None: ...
@vocabularies.command()
@click.option("-v", "--vocabulary", type=click.STRING, required=True)
@click.option("-f", "--filepath", type=click.STRING)
@click.option("-o", "--origin", type=click.STRING)
@with_appcontext
def update(vocabulary: str, filepath: str | None = None, origin: str | None = None) -> None: ...
@vocabularies.command()
@click.option("-v", "--vocabulary", type=click.STRING, required=True)
@click.option("-f", "--filepath", type=click.STRING)
@click.option("-o", "--origin", type=click.STRING)
@click.option("-t", "--target", type=click.STRING)
@click.option("-n", "--num-samples", type=click.INT)
@with_appcontext
def convert(
    vocabulary: str,
    filepath: str | None = None,
    origin: str | None = None,
    target: str | None = None,
    num_samples: int | None = None,
) -> None: ...
@vocabularies.command()
@click.option("-v", "--vocabulary", type=click.STRING, required=True)
@click.option("-i", "--identifier", type=click.STRING, help="Identifier of the vocabulary item to delete.")
@click.option("--all", is_flag=True, default=False)
@with_appcontext
def delete(vocabulary: str, identifier: str, all: bool) -> None: ...
