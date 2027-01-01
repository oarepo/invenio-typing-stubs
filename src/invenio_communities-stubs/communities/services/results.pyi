# Written by rpte-stubs. Put changes into stubs.toml, not here. d09273f8624cb52c
from collections.abc import Generator
from typing import Any

from flask_principal import Identity
from flask_sqlalchemy.pagination import QueryPagination
from invenio_communities.communities.records.api import Community
from invenio_communities.communities.records.models import CommunityFeatured
from invenio_communities.communities.services.links import CommunityLinksTemplate
from invenio_communities.communities.services.service import CommunityService
from invenio_records_resources.services.base.links import LinksTemplate
from invenio_records_resources.services.records.results import RecordItem, RecordList
from invenio_records_resources.services.records.schema import ServiceSchemaWrapper
from invenio_requests.services.results import EntityResolverExpandableField
from opensearch_dsl.response import Response
from opensearch_dsl.response.hit import Hit

type _JSON = dict[str, Any]

class CommunityListResult(RecordList):
    _identity: Identity
    _results: Generator[Hit, None, None] | QueryPagination | Response
    _service: CommunityService
    _schema: ServiceSchemaWrapper
    _params: dict[str, Any] | None
    _links_tpl: LinksTemplate | None
    _links_item_tpl: CommunityLinksTemplate | None
    _expand: bool

    def __init__(
        self,
        service: CommunityService,
        identity: Identity,
        results: Generator[Hit, None, None] | QueryPagination | Response,
        params: _JSON | None = None,
        links_tpl: LinksTemplate | None = None,
        links_item_tpl: CommunityLinksTemplate | None = None,
        schema: ServiceSchemaWrapper | None = None,
        expandable_fields: list[EntityResolverExpandableField] | None = None,
        expand: bool = False,
    ) -> None: ...
    @property
    def hits(self) -> Generator[dict[str, Any], None, None]: ...

class CommunityFeaturedList(CommunityListResult):
    def __len__(self) -> int: ...
    def __iter__(self) -> Generator[dict[str, Any], None, None]: ...
    @property
    def total(self) -> int: ...
    @property
    def hits(self) -> Generator[_JSON, None, None]: ...

class CommunityItem(RecordItem):
    _record: Community | CommunityFeatured

class FeaturedCommunityItem(CommunityItem):
    _record: Community | CommunityFeatured
