# Written by rpte-stubs. Put changes into stubs.toml, not here. ff54b52a765189b4
from flask.app import Flask
from invenio_base.utils import entry_points as entry_points
from invenio_i18n import LazyString as LazyString, lazy_gettext as _
from invenio_records_resources.references.entity_resolvers.base import EntityResolver
from invenio_theme.proxies import current_theme_icons as current_theme_icons

from . import config as config
from .manager import NotificationManager as NotificationManager

class InvenioNotifications(object):
    manager: NotificationManager
    entity_resolvers: dict[str, EntityResolver]

    def __init__(self, app: Flask | None = None) -> None: ...
    def init_app(self, app: Flask) -> None: ...
    def init_config(self, app: Flask) -> None: ...
    def init_manager(self, app: Flask) -> None: ...
    def init_registries(self, app: Flask) -> None: ...

def finalize_app(app: Flask) -> None: ...
