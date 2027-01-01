# Written by rpte-stubs. Put changes into stubs.toml, not here. 6704f555208f556f
import click
from flask.cli import with_appcontext

@click.group()
def instance() -> None: ...
@instance.command("entrypoints")
@click.option(
    "-e", "--entry-point", default=None, metavar="ENTRY_POINT", help="Entry point group name (e.g. invenio_base.apps)"
)
def list_entrypoints(entry_point: str | None) -> None: ...
@instance.command("migrate-secret-key")
@click.option("--old-key", required=True)
@with_appcontext
def migrate_secret_key(old_key: str) -> None: ...
def generate_secret_key() -> str: ...
