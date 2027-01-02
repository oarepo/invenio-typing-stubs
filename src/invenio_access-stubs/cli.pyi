# Written by rpte-stubs. Put changes into stubs.toml, not here. d8143416187d9c40
from collections.abc import Callable

import click
from click.core import Argument, Context, Group, Option, Parameter
from flask.cli import with_appcontext
from flask_principal import Need
from invenio_access.permissions import _Need
from invenio_accounts.models import Role as Role, User as User
from invenio_db import db as db
from werkzeug.local import LocalProxy

from .models import ActionRoles as ActionRoles, ActionUsers as ActionUsers

_current_actions: dict[str, Need | _Need]

def lazy_result(
    f: Callable[[Context, Argument | Option, str], Need | _Need | User | Role],
) -> Callable[[Context, Argument | Option, str], LocalProxy[Need | _Need | User | Role]]: ...
def resultcallback(
    group: Group,
) -> Callable[
    [Callable[[list[Callable[[LocalProxy, str | None], None]], LocalProxy, str | None], None]],
    Callable[[list[Callable[[LocalProxy, str | None], None]], LocalProxy, str | None], None],
]: ...
def commit(f: Callable[..., None]) -> Callable[..., None]: ...
def process_action(ctx: Context, param: Parameter, value: str) -> Need: ...
def process_email(ctx: Context, param: Parameter, value: str) -> User: ...
def process_role(ctx: Context, param: Parameter, value: str) -> Role: ...

option_argument: Callable[[Callable[..., None]], Callable[..., None]]
option_action: Callable[[Callable[..., None]], Callable[..., None]]
option_user: Callable[[Callable[..., None]], Callable[..., None]]
option_role: Callable[[Callable[..., None]], Callable[..., None]]

@click.group()
@with_appcontext
def access() -> None: ...
@access.command()
def allow_action_for_user(user: LocalProxy[User], action: LocalProxy[Need | _Need], argument: str | None) -> None: ...
@access.command()
def allow_action_for_role(role: LocalProxy[Role], action: LocalProxy[Need | _Need], argument: str | None) -> None: ...
@access.command()
def deny_action_for_user(user: LocalProxy[User], action: LocalProxy[Need | _Need], argument: str | None) -> None: ...
@access.command()
def deny_action_for_role(role: LocalProxy[Role], action: LocalProxy[Need | _Need], argument: str | None) -> None: ...
@access.command()
def remove_action_global(action: LocalProxy[Need | _Need], argument: str | None) -> None: ...
@access.command()
def remove_action_from_user(user: LocalProxy[User], action: LocalProxy[Need | _Need], argument: str | None) -> None: ...
@access.command()
def remove_action_from_role(role: LocalProxy[Role], action: LocalProxy[Need | _Need], argument: str | None) -> None: ...
@access.command(name="list")
def list_actions() -> None: ...
@access.command(name="show")
@click.option("-e", "--email", multiple=True, default=[], help="User email address(es).")
@click.option("-r", "--role", multiple=True, default=[], metavar="ROLE", help="Role name(s).")
def show_actions(email: tuple[str], role: tuple[str]) -> None: ...

argument_action: Callable[[Callable[[LocalProxy, str | None], None]], Callable[[LocalProxy, str | None], None]]
argument_user: Callable[
    [Callable[[LocalProxy], Callable[[LocalProxy, str | None], None]]],
    Callable[[LocalProxy], Callable[[LocalProxy, str | None], None]],
]
argument_role: Callable[
    [Callable[[LocalProxy], Callable[[LocalProxy, str | None], None]]],
    Callable[[LocalProxy], Callable[[LocalProxy, str | None], None]],
]

@access.group(name="allow", chain=True)
def allow_action(action: LocalProxy[Need | _Need], argument: str | None) -> None: ...
@allow_action.command("user")
def allow_user(user: LocalProxy[User]) -> Callable[[LocalProxy, str | None], None]: ...
@allow_action.command("role")
def allow_role(role: LocalProxy[Role]) -> Callable[[LocalProxy, str | None], None]: ...
@with_appcontext
def process_allow_action(
    processors: list[Callable[[LocalProxy, str | None], None]], action: LocalProxy[Need | _Need], argument: str | None
) -> None: ...
@access.group(name="deny", chain=True)
def deny_action(action: LocalProxy[Need | _Need], argument: str | None) -> None: ...
@deny_action.command("user")
def deny_user(user: LocalProxy[User]) -> Callable[[LocalProxy, str | None], None]: ...
@deny_action.command("role")
def deny_role(role: LocalProxy[Role]) -> Callable[[LocalProxy, str | None], None]: ...
@with_appcontext
def process_deny_action(
    processors: list[Callable[[LocalProxy, str | None], None]], action: LocalProxy[Need | _Need], argument: str | None
) -> None: ...
@access.group(name="remove", chain=True)
def remove_action(action: LocalProxy[Need | _Need], argument: str | None) -> None: ...
@remove_action.command("global")
def remove_global() -> Callable[[LocalProxy, str | None], None]: ...
@remove_action.command("user")
def remove_user(user: LocalProxy[User]) -> Callable[[LocalProxy, str | None], None]: ...
@remove_action.command("role")
def remove_role(role: LocalProxy[Role]) -> Callable[[LocalProxy, str | None], None]: ...
@with_appcontext
def process_remove_action(
    processors: list[Callable[[LocalProxy, str | None], None]], action: LocalProxy[Need | _Need], argument: str | None
) -> None: ...
