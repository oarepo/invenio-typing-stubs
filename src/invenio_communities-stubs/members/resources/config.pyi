# Written by rpte-stubs. Put changes into stubs.toml, not here. 8663da47de6a467c
from collections.abc import Callable, Mapping
from typing import Any

from flask_resources import HTTPJSONException as HTTPJSONException, create_error_handler as create_error_handler
from flask_resources.responses import ResponseHandler
from invenio_i18n import lazy_gettext as _
from invenio_records_resources.resources import RecordResourceConfig as RecordResourceConfig
from marshmallow.fields import Field

from ...errors import CommunityDeletedError as CommunityDeletedError
from ..errors import AlreadyMemberError as AlreadyMemberError, InvalidMemberError as InvalidMemberError

class MemberResourceConfig(RecordResourceConfig):
    blueprint_name: str | None
    url_prefix: str | None
    routes: Mapping[str, str]
    request_view_args: Mapping[str, Field]
    error_handlers: Mapping[type[Exception], Callable[..., Any]]
    response_handlers: Mapping[str, ResponseHandler]
