# Written by rpte-stubs. Put changes into stubs.toml, not here. 2274470227f868ab
from collections.abc import Callable
from typing import Any

from _typeshed import Incomplete
from flask.wrappers import Response
from invenio_pidstore.models import PersistentIdentifier
from invenio_records.api import Record
from invenio_records_rest.serializers.json import JSONSerializer

def record_responsify(
    serializer: Incomplete | JSONSerializer, mimetype: str
) -> Callable[
    [PersistentIdentifier, Record, int, dict[str, str] | None, Callable[..., dict[str, str]] | None], Response
]: ...
def search_responsify(
    serializer: Incomplete | JSONSerializer, mimetype: str
) -> Callable[
    [
        Callable[..., PersistentIdentifier],
        dict[str, Any],
        int,
        dict[str, str] | None,
        dict[str, str] | None,
        Callable[..., dict[str, str]] | None,
    ],
    Response,
]: ...
def add_link_header(response: Response, links: dict[str, str]) -> None: ...
