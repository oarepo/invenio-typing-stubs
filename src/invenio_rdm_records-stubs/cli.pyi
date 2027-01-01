# Written by rpte-stubs. Put changes into stubs.toml, not here. c4b3744eb8926e83
import click
from click.core import Context
from flask.cli import with_appcontext

COMMUNITY_OWNER_EMAIL: str
USER_EMAIL: str
HELP_MSG_USER: str
ADMIN_EMAIL: str

@click.group()
def rdm_records() -> None: ...
@rdm_records.group(invoke_without_command=True)
@click.pass_context
def demo(ctx: Context) -> None: ...
@demo.command("records")
@click.option("-u", "--user", "user_email", default=USER_EMAIL, show_default=True, help=HELP_MSG_USER)
@click.option("-r", "--records", "n_records", default=100, show_default=True, help="Number of fake records to create")
@with_appcontext
def records(user_email: str, n_records: int) -> None: ...
@demo.command("oai-sets")
@click.option("-u", "--user", "user_email", default=ADMIN_EMAIL, show_default=True, help=HELP_MSG_USER)
@click.option("-r", "--records", "n_records", default=100, show_default=True, help="Number of fake oai sets to create")
@with_appcontext
def oai_sets(user_email: str, n_records: int) -> None: ...
@demo.command("drafts")
@click.option("-u", "--user", "user_email", default=USER_EMAIL, show_default=True, help=HELP_MSG_USER)
@click.option("-d", "--drafts", "n_drafts", default=20, show_default=True, help="Number of fake drafts to create")
@with_appcontext
def drafts(user_email: str, n_drafts: int) -> None: ...
@demo.command("communities")
@click.option("-u", "--user", "user_email", default=COMMUNITY_OWNER_EMAIL, show_default=True, help=HELP_MSG_USER)
@click.option(
    "-c", "--communities", "n_communities", default=5, show_default=True, help="Number of fake communities to create"
)
@with_appcontext
def communities(user_email: str, n_communities: int) -> None: ...
@demo.command("inclusion-requests")
@click.option("-u", "--user", "user_email", default=USER_EMAIL, show_default=True, help=HELP_MSG_USER)
@click.option(
    "-i", "--requests", "n_requests", default=5, show_default=True, help="Number of fake inclusion requests to create"
)
@with_appcontext
def inclusion_requests(user_email: str, n_requests: int) -> None: ...
@demo.command("invitation-requests")
@click.option("-u", "--user", "user_email", default=USER_EMAIL, show_default=True, help=HELP_MSG_USER)
@click.option(
    "-m", "--requests", "n_requests", default=5, show_default=True, help="Number of fake invitation requests to create"
)
@with_appcontext
def invitation_requests(user_email: str, n_requests: int) -> None: ...
@rdm_records.command("fixtures")
@with_appcontext
def create_fixtures() -> None: ...
@rdm_records.command("add-to-fixture")
@click.argument("fixture")
@with_appcontext
def add_to_fixture(fixture: str) -> None: ...
@rdm_records.command("rebuild-index")
@with_appcontext
def rebuild_index() -> None: ...
@rdm_records.group()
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
def create_records_custom_field(field_name: tuple[str, ...]) -> None: ...
@custom_fields.command("exists")
@click.option("-f", "--field-name", type=str, required=True, multiple=False, help="A custom field name to check.")
@with_appcontext
def custom_field_exists_in_records(field_name: str) -> None: ...
