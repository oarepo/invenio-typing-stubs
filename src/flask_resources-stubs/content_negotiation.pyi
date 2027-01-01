# Written by rpte-stubs. Put changes into stubs.toml, not here. 0f5cdb85bd224121
from collections.abc import Callable, Collection

from _typeshed import Incomplete
from flask_resources.config import ConfigAttrValue
from flask_resources.responses import ResponseHandler
from werkzeug.datastructures.accept import MIMEAccept as _MIMEAccept

class ContentNegotiator(object):
    @classmethod
    def match(
        cls,
        mimetypes: Collection[str],
        accept_mimetypes: _MIMEAccept,
        formats_map: dict[str, str],
        fmt: str | None,
        default: str | None = None,
    ) -> str | None: ...
    @classmethod
    def match_by_accept(
        cls, mimetypes: Collection[str], accept_mimetypes: _MIMEAccept, default: str | None = None
    ) -> str | None: ...
    @classmethod
    def match_by_format(cls, formats_map: dict[str, str], fmt: str | None) -> str | None: ...

def with_content_negotiation(
    response_handlers: dict[str, ResponseHandler] | ConfigAttrValue | None = None,
    default_accept_mimetype: ConfigAttrValue | str | None = None,
) -> Callable[..., Incomplete]: ...
