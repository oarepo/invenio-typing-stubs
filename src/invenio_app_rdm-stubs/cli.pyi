# Written by rpte-stubs. Put changes into stubs.toml, not here. ded0be15c63dab28
import click
from flask.cli import with_appcontext

@click.group()
def rdm() -> None: ...
@rdm.group()
def pages() -> None: ...
@pages.command("create")
@click.option("-f", "--force", "force", default=False, is_flag=True, show_default=True, help="Creates static pages.")
@with_appcontext
def create_static_pages(force: bool) -> None: ...
@rdm.command("fixtures")
@with_appcontext
def create_fixtures() -> None: ...
@rdm.command("rebuild-all-indices")
@click.option("-o", "--order", default="")
@with_appcontext
def rebuild_all_indices(order: str) -> None: ...
