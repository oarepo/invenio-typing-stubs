# Written by rpte-stubs. Put changes into stubs.toml, not here. 0cd3bb64bc3b4eba
from collections.abc import Callable
from pathlib import Path
from typing import NoReturn

from click import group, option, pass_context
from click.core import Context
from click.decorators import FC
from flask.cli import FlaskGroup, with_appcontext
from invenio_base.app import create_cli as create_cli

from .factory import create_app as create_app
from .rpc import RPCServer as RPCServer, ServerStop as ServerStop, send_request as send_request

cli: FlaskGroup

def _socket_path(value: str) -> Path: ...
def _ensure_socket_is_free(socket_path: Path) -> None: ...
def _request_or_fail(
    socket_path: str, payload: dict[str, list[str]], fds: list[int] | None = None
) -> dict[str, int]: ...

socket_option: Callable[[FC], FC]

@group()
def rpc_server() -> None: ...
@rpc_server.command("start")
@with_appcontext
def rpc_server_start(socket_path: str) -> None: ...
@rpc_server.command("send", context_settings={"allow_extra_args": True, "ignore_unknown_options": True})
@option("--socket", "socket_path", required=True, help="Path to the server socket.")
@pass_context
def rpc_server_send(ctx: Context, socket_path: str) -> NoReturn: ...
