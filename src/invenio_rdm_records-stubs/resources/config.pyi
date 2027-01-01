# Written by rpte-stubs. Put changes into stubs.toml, not here. dbf7ad995a929e36
from collections.abc import Callable, Mapping
from typing import Any

from _typeshed import Incomplete
from flask_resources import RequestBodyParser, ResourceConfig, ResponseHandler
from invenio_collections.resources.config import CollectionsResourceConfig
from invenio_communities.communities.resources import CommunityResourceConfig
from invenio_drafts_resources.resources import RecordResourceConfig
from invenio_records_resources.resources.files import FileResourceConfig
from invenio_records_resources.services.base.config import ConfiguratorMixin, FromConfig
from invenio_records_resources.services.base.links import Link
from invenio_requests.resources.requests.config import RequestSearchRequestArgsSchema
from marshmallow.fields import Field, String
from marshmallow.schema import Schema
from werkzeug.wrappers.response import Response

from ..services.errors import GrantExistsError

type _Fields = Mapping[str, Field]

def csl_url_args_retriever() -> tuple[str | None, str | None]: ...
def _bibliography_headers(obj_or_list: dict[str, Any], code: int, many: bool = False) -> dict[str, str]: ...

DATAPACKAGE_PROFILE: str
ROCRATE_PROFILE: str
record_serializers: dict[str, ResponseHandler]
error_handlers: dict[type[Exception], Callable[[Exception], Response]]

class RDMRecordResourceConfig(RecordResourceConfig, ConfiguratorMixin):
    blueprint_name: str
    url_prefix: str
    routes: dict[str, str]
    request_view_args: Mapping[str, Field]
    request_read_args: _Fields
    request_body_parsers: Mapping[str, RequestBodyParser]
    request_search_args: FromConfig
    response_handlers: FromConfig
    error_handlers: FromConfig

class RDMRecordFilesResourceConfig(FileResourceConfig, ConfiguratorMixin):
    blueprint_name: str
    url_prefix: str
    error_handlers: dict[type[Exception], Callable[..., Any]]

class RDMDraftFilesResourceConfig(FileResourceConfig, ConfiguratorMixin):
    blueprint_name: str
    url_prefix: str
    response_handlers: dict[str, ResponseHandler]

class RDMRecordMediaFilesResourceConfig(FileResourceConfig, ConfiguratorMixin):
    blueprint_name: str
    url_prefix: str
    routes: dict[str, str]
    error_handlers: dict[type[Exception], Callable[..., Any]]
    response_handlers: dict[str, ResponseHandler]

class RDMDraftMediaFilesResourceConfig(FileResourceConfig, ConfiguratorMixin):
    blueprint_name: str
    url_prefix: str
    routes: dict[str, str]
    response_handlers: dict[str, ResponseHandler]

record_links_error_handlers: dict[type[LookupError], Callable[[Exception], Response]]
grants_error_handlers: dict[type[LookupError | GrantExistsError], Callable[[Exception], Response]]
user_access_error_handlers: dict[type[LookupError], Callable[[Exception], Response]]
group_access_error_handlers: dict[type[LookupError], Callable[[Exception], Response]]

class RDMParentRecordLinksResourceConfig(RecordResourceConfig, ConfiguratorMixin):
    blueprint_name: str
    url_prefix: str
    routes: dict[str, str]
    links_config: dict[str, Incomplete]
    request_view_args: Mapping[str, Field]
    response_handlers: dict[str, ResponseHandler]
    error_handlers: dict[type[Exception], Callable[..., Any]]

class RDMParentGrantsResourceConfig(RecordResourceConfig, ConfiguratorMixin):
    blueprint_name: str
    url_prefix: str
    routes: dict[str, str]
    links_config: dict[str, type[Schema]]
    request_view_args: Mapping[str, Field]
    request_extra_args: _Fields
    response_handlers: dict[str, ResponseHandler]
    error_handlers: dict[type[Exception], Callable[..., Any]]

class RDMGrantUserAccessResourceConfig(RecordResourceConfig, ConfiguratorMixin):
    blueprint_name: str
    url_prefix: str
    routes: dict[str, str]
    links_config: dict[str, dict[str, type[Link]]]
    request_view_args: Mapping[str, Field]
    grant_subject_type: str
    response_handlers: dict[str, ResponseHandler]
    error_handlers: dict[type[Exception], Callable[..., Any]]

class RDMGrantGroupAccessResourceConfig(RecordResourceConfig, ConfiguratorMixin):
    blueprint_name: str
    url_prefix: str
    routes: dict[str, str]
    links_config: dict[str, type[Schema]]
    request_view_args: Mapping[str, Field]
    grant_subject_type: str
    response_handlers: dict[str, ResponseHandler]
    error_handlers: dict[type[Exception], Callable[..., Any]]

class RDMCommunityRecordsResourceConfig(RecordResourceConfig, ConfiguratorMixin):
    blueprint_name: str
    url_prefix: str
    routes: dict[str, str]
    response_handlers: FromConfig
    request_search_args: FromConfig

class RDMRecordCommunitiesResourceConfig(CommunityResourceConfig, ConfiguratorMixin):
    blueprint_name: str
    url_prefix: str
    routes: dict[str, str]
    request_extra_args: _Fields
    error_handlers: dict[type[Exception], Callable[..., Any]]

class RDMRecordRequestsResourceConfig(ResourceConfig, ConfiguratorMixin):
    blueprint_name: str
    url_prefix: str
    routes: dict[str, str]
    request_search_args: type[RequestSearchRequestArgsSchema]
    request_view_args: dict[str, String]
    request_extra_args: _Fields
    response_handlers: dict[str, ResponseHandler]

class RDMCollectionsResourceConfig(CollectionsResourceConfig):
    response_handlers: dict[str, ResponseHandler]
