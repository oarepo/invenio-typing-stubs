# Written by rpte-stubs. Put changes into stubs.toml, not here. 54c2881b213054c5
import sys
from _io import TextIOWrapper
from collections.abc import Callable

import click
from click.core import Context, Option
from flask.cli import with_appcontext

from .engine import SEARCH_DISTRIBUTION as SEARCH_DISTRIBUTION, search as search
from .proxies import current_search as current_search, current_search_client as current_search_client

def abort_if_false(ctx: Context, param: Option, value: bool) -> None: ...
def search_version_check(f: Callable[..., None]) -> Callable[..., None]: ...
@click.group()
def index() -> None: ...
@index.command()
@with_appcontext
def check() -> None: ...
@index.command()
@click.option("--force", is_flag=True, default=False)
@with_appcontext
def init(force: bool) -> None: ...
@index.command()
@click.option(
    "--yes-i-know",
    is_flag=True,
    callback=abort_if_false,
    expose_value=False,
    prompt="Do you know that you are going to destroy all indexes?",
)
@click.option("--force", is_flag=True, default=False)
@with_appcontext
def destroy(force: bool) -> None: ...
@index.command()
@click.argument("index_name")
@click.option("-b", "--body", type=click.File("r"), default=sys.stdin)
@click.option("--force", is_flag=True, default=False)
@click.option("--verbose", is_flag=True, default=False)
@with_appcontext
def create(index_name: str, body: TextIOWrapper, force: bool, verbose: bool) -> None: ...
@index.command()
@click.argument("index_name")
@click.option("--check/--no-check", is_flag=True, default=True)
@with_appcontext
def update(index_name: str, check: bool = True) -> None: ...
@index.command("list")
@click.option("-a", "--only-active", is_flag=True, default=False)
@click.option("--only-aliases", is_flag=True, default=False)
@click.option("--verbose", is_flag=True, default=False)
@with_appcontext
def list_cmd(only_active: bool, only_aliases: bool, verbose: bool) -> None: ...
@index.command()
@click.argument("index_name")
@click.option("--force", is_flag=True, default=False)
@click.option("--verbose", is_flag=True, default=False)
@click.option(
    "--yes-i-know",
    is_flag=True,
    callback=abort_if_false,
    expose_value=False,
    prompt="Do you know that you are going to delete the index?",
)
@with_appcontext
def delete(index_name: str, force: bool, verbose: bool) -> None: ...
@index.command()
@click.argument("index_name")
@click.option("-i", "--identifier", default=None)
@click.option("-b", "--body", type=click.File("r"), default=sys.stdin)
@click.option("--force", is_flag=True, default=False)
@click.option("--verbose", is_flag=True, default=False)
@with_appcontext
def put(index_name: str, identifier: str, body: TextIOWrapper, force: bool, verbose: bool) -> None: ...
