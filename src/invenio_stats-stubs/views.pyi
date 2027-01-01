# Written by rpte-stubs. Put changes into stubs.toml, not here. a971d80e3b02f40b
from typing import Any

from flask.blueprints import Blueprint as _Blueprint
from flask.typing import RouteCallable
from flask.wrappers import Response
from invenio_i18n import gettext as _
from invenio_rest.views import ContentNegotiatedMethodView as ContentNegotiatedMethodView
from invenio_search.engine import search as search

from .errors import InvalidRequestInputError as InvalidRequestInputError, UnknownQueryError as UnknownQueryError
from .proxies import current_stats as current_stats
from .utils import current_user as current_user

blueprint: _Blueprint

class StatsQueryResource(ContentNegotiatedMethodView):
    view_name: str

    def __init__(self, **kwargs: Any) -> None: ...
    def post(self, **kwargs: Any) -> Response: ...

stats_view: RouteCallable
