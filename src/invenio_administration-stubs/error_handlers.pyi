# Written by rpte-stubs. Put changes into stubs.toml, not here. e951e672e9fbe867
from collections.abc import Callable

from flask.app import Flask
from flask.blueprints import Blueprint
from flask_babel.speaklater import LazyString
from invenio_i18n import lazy_gettext as _
from invenio_theme import views as theme_views
from werkzeug.exceptions import Forbidden, InternalServerError, NotFound, TooManyRequests, Unauthorized

_ERROR_CONTENT: dict[int, dict[str, LazyString]]
_ADMIN_ERROR_CODES: tuple[int, int, int, int, int]

def _is_administration_request() -> bool: ...
def _render_administration_error(error: Forbidden) -> tuple[str, int]: ...
def _administration_error_or_theme(
    error: NotFound,
    theme_handler: Callable[[Unauthorized], tuple[str, int]]
    | Callable[[Forbidden], tuple[str, int]]
    | Callable[[NotFound], tuple[str, int]]
    | Callable[[TooManyRequests], tuple[str, int]]
    | Callable[[InternalServerError], tuple[str, int]],
) -> tuple[str, int]: ...
def register_blueprint_error_handlers(blueprint: Blueprint) -> None: ...
def register_administration_error_handlers(app: Flask) -> None: ...
