# Written by rpte-stubs. Put changes into stubs.toml, not here. 8d0d5042c7f3d6e4
import click
from flask.cli import with_appcontext

@click.group(chain=True)
def queues() -> None: ...
@queues.command("list")
@click.option("--declared", is_flag=True, help="show declared queues.")
@click.option("--undeclared", is_flag=True, help="show undeclared queues.")
@with_appcontext
def list(declared: bool, undeclared: bool) -> None: ...
@queues.command("declare")
@click.argument("queues", nargs=-1)
@with_appcontext
def declare(queues: tuple[str, ...]) -> None: ...
@queues.command("purge")
@click.argument("queues", nargs=-1)
@click.option("--force", is_flag=True, default=False)
@with_appcontext
def purge_queues(force: bool = False, queues: tuple[str, ...] | None = None) -> None: ...
@queues.command("delete")
@click.argument("queues", nargs=-1)
@with_appcontext
def delete_queue(queues: tuple[str, ...]) -> None: ...
