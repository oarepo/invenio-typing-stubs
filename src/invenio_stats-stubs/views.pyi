# Written by rpte-stubs. Put changes into stubs.toml, not here. 993cae2c9df9f917
from typing import Any

from flask.blueprints import Blueprint as _Blueprint
from flask.typing import RouteCallable
from flask.wrappers import Response
from invenio_rest.views import ContentNegotiatedMethodView

blueprint: _Blueprint

class StatsQueryResource(ContentNegotiatedMethodView):
    view_name: str

    def __init__(self, **kwargs: Any) -> None: ...
    def post(self, **kwargs: Any) -> Response: ...

stats_view: RouteCallable
