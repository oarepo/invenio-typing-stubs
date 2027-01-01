# Written by rpte-stubs. Put changes into stubs.toml, not here. 5f0c8ddda819a6af
from collections.abc import Callable

import click
from click.core import Context, Option
from flask.cli import with_appcontext
from invenio_accounts.models import User
from werkzeug.local import LocalProxy

def lazy_result(
    f: Callable[[Context, Option, str | None], User | None] | Callable[[Context, Option, tuple[str]], tuple[str]],
) -> (
    Callable[[Context, Option, str | None], LocalProxy[User | None]]
    | Callable[[Context, Option, tuple[str]], LocalProxy[tuple[str]]]
): ...
def process_user(ctx: Context, param: Option, value: str) -> User: ...
def process_scopes(ctx: Context, param: Option, values: tuple[str]) -> tuple[str]: ...
@click.group()
def tokens() -> None: ...
@tokens.command("create")
@click.option("-n", "--name", required=True)
@click.option("-u", "--user", required=True, callback=process_user, help="User ID or email.")
@click.option("-s", "--scope", "scopes", multiple=True, callback=process_scopes)
@click.option("-i", "--internal", is_flag=True)
@with_appcontext
def tokens_create(name: str, user: LocalProxy, scopes: LocalProxy, internal: bool) -> None: ...
@tokens.command("delete")
@click.option("-n", "--name")
@click.option("-u", "--user", callback=process_user, help="User ID or email.")
@click.option("--token", "read_access_token", is_flag=True)
@click.option("--force", is_flag=True)
@with_appcontext
def tokens_delete(
    name: str | None = None, user: LocalProxy | None = None, read_access_token: bool | None = None, force: bool = False
) -> None: ...
