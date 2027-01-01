# Written by rpte-stubs. Put changes into stubs.toml, not here. 807b59c62ecc0dd0
from uuid import UUID

import click
from click.core import Context, Option
from flask.cli import with_appcontext
from invenio_db import db as db
from invenio_pidstore.models import PIDStatus

def process_status(ctx: Context, param: Option, value: str | None) -> PIDStatus | None: ...
@click.group()
def pid() -> None: ...
@pid.command()
@click.argument("pid_type")
@click.argument("pid_value")
@click.option("-s", "--status", default="NEW", callback=process_status)
@click.option("-t", "--type", "object_type", default=None)
@click.option("-i", "--uuid", "object_uuid", default=None)
@with_appcontext
def create(
    pid_type: str, pid_value: str, status: PIDStatus, object_type: str | None, object_uuid: str | UUID | None
) -> None: ...
@pid.command()
@click.argument("pid_type")
@click.argument("pid_value")
@click.option("-s", "--status", default=None, callback=process_status)
@click.option("-t", "--type", "object_type", required=True)
@click.option("-i", "--uuid", "object_uuid", required=True)
@click.option("--overwrite", is_flag=True, default=False)
@with_appcontext
def assign(
    pid_type: str, pid_value: str, status: PIDStatus, object_type: str, object_uuid: str | UUID | None, overwrite: bool
) -> None: ...
@pid.command()
@click.argument("pid_type")
@click.argument("pid_value")
@with_appcontext
def unassign(pid_type: str, pid_value: str) -> None: ...
@pid.command("get")
@click.argument("pid_type")
@click.argument("pid_value")
@with_appcontext
def get_object(pid_type: str, pid_value: str) -> None: ...
@pid.command("dereference")
@click.argument("object_type")
@click.argument("object_uuid")
@click.option("-s", "--status", default=None, callback=process_status)
@with_appcontext
def dereference_object(object_type: str, object_uuid: str | UUID | None, status: PIDStatus | None) -> None: ...
