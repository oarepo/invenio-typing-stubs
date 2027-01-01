# Written by rpte-stubs. Put changes into stubs.toml, not here. ae42e983b2384e0f
import click
from flask.cli import with_appcontext

__all__ = ("collect",)

@click.command()
@click.option("-v", "--verbose", default=False, is_flag=True)
@with_appcontext
def collect(verbose: bool = False) -> None: ...
