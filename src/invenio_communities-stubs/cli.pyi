# Written by rpte-stubs. Put changes into stubs.toml, not here. aaeadc80f681af09
import click
from flask.cli import with_appcontext

@click.group()
def communities() -> None: ...
@click.group()
def identity_cache() -> None: ...
@identity_cache.command("clear")
@with_appcontext
def clear() -> None: ...
@communities.command("demo")
@with_appcontext
def demo() -> None: ...
@communities.command("rebuild-index")
@with_appcontext
def rebuild_index() -> None: ...
@communities.group()
def custom_fields() -> None: ...
@custom_fields.command("init")
@click.option(
    "-f",
    "--field-name",
    type=str,
    required=False,
    multiple=True,
    help="A custom field name to create. If not provided, all custom fields will be created.",
)
@with_appcontext
def create_communities_custom_field(field_name: tuple[str, ...]) -> None: ...
@custom_fields.command("exists")
@click.option("-f", "--field-name", type=str, required=True, multiple=False, help="A custom field name to check.")
@with_appcontext
def custom_field_exists_in_communities(field_name: str) -> None: ...
