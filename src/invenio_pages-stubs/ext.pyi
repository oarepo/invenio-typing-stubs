# Written by rpte-stubs. Put changes into stubs.toml, not here. b65649732156bbd0
from typing import Any

from flask.app import Flask
from invenio_db import db as db
from invenio_files_rest.app import Flask as _Flask
from jinja2.sandbox import SandboxedEnvironment

from . import config as config
from .records.models import PageModel as Page
from .resources import PageResource as PageResource, PageResourceConfig as PageResourceConfig
from .services import PageService as PageService, PageServiceConfig as PageServiceConfig
from .views import add_url_rule as add_url_rule, handle_not_found as handle_not_found, render_page as render_page

class InvenioPages(object):
    _jinja_env: SandboxedEnvironment | None
    app: _Flask
    pages_service: PageService
    pages_resource: PageResource

    def __init__(self, app: Flask | None = None) -> None: ...
    @staticmethod
    def wrap_errorhandler(app: Flask) -> None: ...
    @property
    def jinja_env(self) -> SandboxedEnvironment: ...
    def render_template(self, source: str, **kwargs_context: Any) -> str: ...
    def init_app(self, app: Flask) -> InvenioPages: ...
    def init_config(self, app: Flask) -> None: ...
    def init_services(self, app: Flask) -> None: ...
    def init_resources(self, app: Flask) -> None: ...

class InvenioPagesREST(InvenioPages): ...
