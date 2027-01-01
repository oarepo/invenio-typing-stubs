# Written by rpte-stubs. Put changes into stubs.toml, not here. df3d70ffbbfcdb10
import click
from click.core import Context, Option
from flask.cli import with_appcontext
from sqlalchemy.engine.url import URL

from .proxies import current_db as current_db
from .utils import (
    create_alembic_version_table as create_alembic_version_table,
    drop_alembic_version_table as drop_alembic_version_table,
)

def abort_if_false(ctx: Context, param: Option, value: bool) -> None: ...
def render_url(url: URL) -> str: ...
@click.group(chain=True)
def db() -> None: ...
@db.command()
@click.option("-v", "--verbose", is_flag=True, default=False)
@with_appcontext
def create(verbose: bool) -> None: ...
@db.command()
@click.option("-v", "--verbose", is_flag=True, default=False)
@click.option(
    "--yes-i-know",
    is_flag=True,
    callback=abort_if_false,
    expose_value=False,
    prompt="Do you know that you are going to drop the db?",
)
@with_appcontext
def drop(verbose: bool) -> None: ...
@db.command()
@with_appcontext
def init() -> None: ...
@db.command()
@click.option(
    "--yes-i-know",
    is_flag=True,
    callback=abort_if_false,
    expose_value=False,
    prompt="Do you know that you are going to destroy the db?",
)
@with_appcontext
def destroy() -> None: ...
