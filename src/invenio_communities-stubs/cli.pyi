# Written by rpte-stubs. Put changes into stubs.toml, not here. 11e25555a9041225
import click
from flask.cli import with_appcontext
from invenio_access.permissions import system_identity as system_identity
from invenio_records_resources.services.custom_fields.errors import CustomFieldsException as CustomFieldsException
from invenio_records_resources.services.custom_fields.mappings import Mapping as Mapping
from invenio_records_resources.services.custom_fields.validate import validate_custom_fields as validate_custom_fields
from invenio_search import current_search_client as current_search_client
from invenio_search.engine import dsl as dsl, search as search_engine
from invenio_search.utils import build_alias_name as build_alias_name

from .fixtures.demo import create_fake_community as create_fake_community
from .fixtures.tasks import create_demo_community as create_demo_community
from .proxies import current_communities as current_communities, current_identities_cache as current_identities_cache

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
