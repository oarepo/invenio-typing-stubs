# Written by rpte-stubs. Put changes into stubs.toml, not here. cf7dda334ce083df
import click
from flask.cli import with_appcontext

from .proxies import current_assets as current_assets

__all__ = ("collect",)

@click.command()
@click.option("-v", "--verbose", default=False, is_flag=True)
@with_appcontext
def collect(verbose: bool = False) -> None: ...
