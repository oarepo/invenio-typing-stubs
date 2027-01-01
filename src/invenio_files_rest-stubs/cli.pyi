# Written by rpte-stubs. Put changes into stubs.toml, not here. 4ec546d75150d7f4
import click
from click_default_group import DefaultGroup
from flask.cli import with_appcontext
from invenio_db import db as db

from .models import Location as Location

@click.group()
def files() -> None: ...
@files.group()
def bucket() -> None: ...
@bucket.command()
@with_appcontext
def touch() -> None: ...
@bucket.command()
@click.argument("source", type=click.Path(exists=True, resolve_path=True))
@click.argument("bucket")
@click.option("--checksum/--no-checksum", default=False)
@click.option("--key-prefix", default="")
@with_appcontext
def cp(source: str, bucket: str, checksum: bool, key_prefix: str) -> None: ...
def _unset_default_location() -> None: ...
@files.group(cls=DefaultGroup, default="create")
def location() -> None: ...
@location.command()
@click.argument("name")
@click.argument("uri")
@click.option("--default", is_flag=True, default=False)
@with_appcontext
def create(name: str, uri: str, default: bool) -> None: ...
@location.command()
@with_appcontext
def list() -> None: ...
@location.command()
@click.argument("name")
@with_appcontext
def set_default(name: str) -> None: ...
