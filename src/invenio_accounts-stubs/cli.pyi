# Written by rpte-stubs. Put changes into stubs.toml, not here. b17199401a3645a8
from collections.abc import Callable
from typing import Any

import click
from flask.cli import with_appcontext
from invenio_accounts.datastore import SessionAwareSQLAlchemyUserDatastore
from invenio_db import db as db

from .models import DomainCategory as DomainCategory

_datastore: SessionAwareSQLAlchemyUserDatastore

def commit(fn: Callable[..., None]) -> Callable[..., None]: ...
@click.group()
def users() -> None: ...
@click.group()
def roles() -> None: ...
@click.group()
def domains() -> None: ...
@users.command("create")
@click.argument("email")
@click.password_option()
@click.option("-a", "--active", default=False, is_flag=True)
@click.option("-c", "--confirm", default=False, is_flag=True)
@click.option("-p", "--profile")
@click.option("-u", "--username", help="Username for the new user account")
@with_appcontext
def users_create(email: str, password: str, active: bool, confirm: bool, profile: str, username: str) -> None: ...
@roles.command("create")
@click.argument("name")
@click.option("-d", "--description", default=None)
@with_appcontext
def roles_create(**kwargs: Any) -> None: ...
@roles.command("add")
@click.argument("user")
@click.argument("role")
@with_appcontext
def roles_add(user: str, role: str) -> None: ...
@roles.command("remove")
@click.argument("user")
@click.argument("role")
@with_appcontext
def roles_remove(user: str, role: str) -> None: ...
@users.command("activate")
@click.argument("user")
@with_appcontext
def users_activate(user: str) -> None: ...
@users.command("deactivate")
@click.argument("user")
@with_appcontext
def users_deactivate(user: str) -> None: ...
@domains.command("create")
@click.argument("domain")
@with_appcontext
def domains_create(domain: str) -> None: ...
