# Written by rpte-stubs. Put changes into stubs.toml, not here. ecc6b1fba993a106
import click
from flask.cli import with_appcontext
from invenio_access.permissions import system_identity as system_identity
from invenio_records_resources.proxies import current_service_registry as current_service_registry

from .fixtures import FixturesEngine as FixturesEngine, Pages as Pages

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
