# Written by rpte-stubs. Put changes into stubs.toml, not here. 9400bc25608c1ec4
from collections.abc import Callable, Mapping
from typing import Any

from _typeshed import Incomplete
from flask_resources import (
    JSONDeserializer as JSONDeserializer,
    JSONSerializer as JSONSerializer,
    RequestBodyParser as RequestBodyParser,
    ResourceConfig as ResourceConfig,
    ResponseHandler as ResponseHandler,
    create_error_handler as create_error_handler,
    resource_requestctx as resource_requestctx,
)
from invenio_collections.resources.config import CollectionsResourceConfig as CollectionsResourceConfig
from invenio_communities.communities.resources import CommunityResourceConfig as CommunityResourceConfig
from invenio_communities.communities.resources.config import community_error_handlers as community_error_handlers
from invenio_drafts_resources.resources import RecordResourceConfig as RecordResourceConfig
from invenio_drafts_resources.resources.records.args import SearchRequestArgsSchema
from invenio_i18n import lazy_gettext as _
from invenio_records.systemfields.relations import InvalidRelationValue as InvalidRelationValue
from invenio_records_resources.resources.errors import ErrorHandlersMixin as ErrorHandlersMixin
from invenio_records_resources.resources.files import FileResourceConfig as FileResourceConfig
from invenio_records_resources.resources.records.headers import etag_headers as etag_headers
from invenio_records_resources.services.base.config import (
    ConfiguratorMixin as ConfiguratorMixin,
    FromConfig as FromConfig,
)
from invenio_records_resources.services.base.links import Link
from invenio_requests.resources.requests.config import RequestSearchRequestArgsSchema as RequestSearchRequestArgsSchema
from marshmallow.fields import Field, String
from marshmallow.schema import Schema
from werkzeug.wrappers.response import Response

from ..services.errors import (
    AccessRequestExistsError as AccessRequestExistsError,
    CommunityRequiredError as CommunityRequiredError,
    DeletionStatusException as DeletionStatusException,
    GrantExistsError as GrantExistsError,
    InvalidAccessRestrictions as InvalidAccessRestrictions,
    RecordDeletedException as RecordDeletedException,
    RecordSubmissionClosedCommunityError as RecordSubmissionClosedCommunityError,
    ReviewExistsError as ReviewExistsError,
    ReviewNotFoundError as ReviewNotFoundError,
    ReviewStateError as ReviewStateError,
    ValidationErrorWithMessageAsList as ValidationErrorWithMessageAsList,
)
from .args import RDMSearchRequestArgsSchema as RDMSearchRequestArgsSchema
from .deserializers import ROCrateJSONDeserializer as ROCrateJSONDeserializer
from .deserializers.errors import DeserializerError as DeserializerError
from .errors import (
    HTTPJSONException as HTTPJSONException,
    HTTPJSONValidationWithMessageAsListException as HTTPJSONValidationWithMessageAsListException,
)
from .serializers import (
    BibtexSerializer as BibtexSerializer,
    CSLJSONSerializer as CSLJSONSerializer,
    CSVRecordSerializer as CSVRecordSerializer,
    DataCite45JSONSerializer as DataCite45JSONSerializer,
    DataCite45XMLSerializer as DataCite45XMLSerializer,
    DataPackageSerializer as DataPackageSerializer,
    DCATSerializer as DCATSerializer,
    DublinCoreXMLSerializer as DublinCoreXMLSerializer,
    FAIRSignpostingProfileLvl2Serializer as FAIRSignpostingProfileLvl2Serializer,
    GeoJSONSerializer as GeoJSONSerializer,
    MARCXMLSerializer as MARCXMLSerializer,
    SchemaorgJSONLDSerializer as SchemaorgJSONLDSerializer,
    StringCitationSerializer as StringCitationSerializer,
    UIJSONSerializer as UIJSONSerializer,
)

type _Fields = Mapping[str, Field]

def csl_url_args_retriever() -> tuple[str | None, str | None]: ...
def _bibliography_headers(obj_or_list: dict[str, Any], code: int, many: bool = False) -> dict[str, str]: ...

DATAPACKAGE_PROFILE: str
ROCRATE_PROFILE: str
record_serializers: dict[str, ResponseHandler]
error_handlers: dict[type[Exception], Callable[[Exception], Response]]

class RDMRecordResourceConfig(RecordResourceConfig, ConfiguratorMixin):
    blueprint_name: str | None
    url_prefix: str | None
    routes: Mapping[str, str]
    request_view_args: Mapping[str, Field]
    request_read_args: _Fields
    request_body_parsers: Mapping[str, RequestBodyParser]
    request_search_args: type[SearchRequestArgsSchema]
    response_handlers: Mapping[str, ResponseHandler]
    error_handlers: Mapping[type[Exception], Callable[..., Any]]

class RDMRecordFilesResourceConfig(FileResourceConfig, ConfiguratorMixin):
    blueprint_name: str | None
    url_prefix: str | None
    error_handlers: Mapping[type[Exception], Callable[..., Any]]

class RDMDraftFilesResourceConfig(FileResourceConfig, ConfiguratorMixin):
    blueprint_name: str | None
    url_prefix: str | None
    response_handlers: Mapping[str, ResponseHandler]

class RDMRecordMediaFilesResourceConfig(FileResourceConfig, ConfiguratorMixin):
    blueprint_name: str | None
    url_prefix: str | None
    routes: Mapping[str, str]
    error_handlers: Mapping[type[Exception], Callable[..., Any]]
    response_handlers: Mapping[str, ResponseHandler]

class RDMDraftMediaFilesResourceConfig(FileResourceConfig, ConfiguratorMixin):
    blueprint_name: str | None
    url_prefix: str | None
    routes: Mapping[str, str]
    response_handlers: Mapping[str, ResponseHandler]

record_links_error_handlers: dict[type[LookupError], Callable[[Exception], Response]]
grants_error_handlers: dict[type[LookupError | GrantExistsError], Callable[[Exception], Response]]
user_access_error_handlers: dict[type[LookupError], Callable[[Exception], Response]]
group_access_error_handlers: dict[type[LookupError], Callable[[Exception], Response]]

class RDMParentRecordLinksResourceConfig(RecordResourceConfig, ConfiguratorMixin):
    blueprint_name: str | None
    url_prefix: str | None
    routes: Mapping[str, str]
    links_config: dict[str, Incomplete]
    request_view_args: Mapping[str, Field]
    response_handlers: Mapping[str, ResponseHandler]
    error_handlers: Mapping[type[Exception], Callable[..., Any]]

class RDMParentGrantsResourceConfig(RecordResourceConfig, ConfiguratorMixin):
    blueprint_name: str | None
    url_prefix: str | None
    routes: Mapping[str, str]
    links_config: dict[str, type[Schema]]
    request_view_args: Mapping[str, Field]
    request_extra_args: _Fields
    response_handlers: Mapping[str, ResponseHandler]
    error_handlers: Mapping[type[Exception], Callable[..., Any]]

class RDMGrantUserAccessResourceConfig(RecordResourceConfig, ConfiguratorMixin):
    blueprint_name: str | None
    url_prefix: str | None
    routes: Mapping[str, str]
    links_config: dict[str, dict[str, type[Link]]]
    request_view_args: Mapping[str, Field]
    grant_subject_type: str
    response_handlers: Mapping[str, ResponseHandler]
    error_handlers: Mapping[type[Exception], Callable[..., Any]]

class RDMGrantGroupAccessResourceConfig(RecordResourceConfig, ConfiguratorMixin):
    blueprint_name: str | None
    url_prefix: str | None
    routes: Mapping[str, str]
    links_config: dict[str, type[Schema]]
    request_view_args: Mapping[str, Field]
    grant_subject_type: str
    response_handlers: Mapping[str, ResponseHandler]
    error_handlers: Mapping[type[Exception], Callable[..., Any]]

class RDMCommunityRecordsResourceConfig(RecordResourceConfig, ConfiguratorMixin):
    blueprint_name: str | None
    url_prefix: str | None
    routes: Mapping[str, str]
    response_handlers: Mapping[str, ResponseHandler]
    request_search_args: type[SearchRequestArgsSchema]

class RDMRecordCommunitiesResourceConfig(CommunityResourceConfig, ConfiguratorMixin):
    blueprint_name: str | None
    url_prefix: str | None
    routes: Mapping[str, str]
    request_extra_args: _Fields
    error_handlers: Mapping[type[Exception], Callable[..., Any]]

class RDMRecordRequestsResourceConfig(ResourceConfig, ConfiguratorMixin):
    blueprint_name: str | None
    url_prefix: str | None
    routes: Mapping[str, str]
    request_search_args: type[RequestSearchRequestArgsSchema]
    request_view_args: dict[str, String]
    request_extra_args: _Fields
    response_handlers: Mapping[str, ResponseHandler]

class RDMCollectionsResourceConfig(CollectionsResourceConfig):
    response_handlers: Mapping[str, ResponseHandler]
