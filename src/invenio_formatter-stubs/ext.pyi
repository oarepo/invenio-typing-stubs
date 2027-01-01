# Written by rpte-stubs. Put changes into stubs.toml, not here. fd2e10cfffdb1c49
from flask.app import Flask

from . import config as config
from .filters.datetime import (
    format_arrow as format_arrow,
    from_isodate as from_isodate,
    from_isodatetime as from_isodatetime,
    naturaltime as naturaltime,
    to_arrow as to_arrow,
)
from .filters.html import sanitize_html as sanitize_html
from .views import create_badge_blueprint as create_badge_blueprint

class InvenioFormatter(object):
    def __init__(self, app: Flask | None = None) -> None: ...
    def init_app(self, app: Flask) -> None: ...
    @staticmethod
    def init_config(app: Flask) -> None: ...
