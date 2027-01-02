# Written by rpte-stubs. Put changes into stubs.toml, not here. 457af38396e7b71c
from collections.abc import Iterator
from typing import Any, type_check_only

from flask_principal import Identity
from flask_sqlalchemy.model import Model
from invenio_communities.communities.entity_resolvers import pick_fields as pick_fields
from invenio_communities.communities.schema import CommunityGhostSchema as CommunityGhostSchema
from invenio_communities.communities.services.service import CommunityService
from invenio_communities.proxies import current_communities as current_communities
from invenio_rdm_records.records.api import RDMDraft, RDMRecord
from invenio_records_resources.services.base.results import (
    ServiceItemResult as ServiceItemResult,
    ServiceListResult as ServiceListResult,
)
from invenio_records_resources.services.records.results import (
    ExpandableField as ExpandableField,
    RecordItem,
    RecordList as RecordList,
)
from invenio_users_resources.proxies import current_user_resources as current_user_resources
from invenio_users_resources.services.users.service import UsersService

from .dummy import DummyExpandingService as DummyExpandingService

type _JSON = dict[str, Any]

@type_check_only
class RDMRecordItem(RecordItem):
    _record: RDMRecord

    @property
    def _obj(self) -> RDMRecord: ...

@type_check_only
class RDMDraftItem(RecordItem):
    _record: RDMDraft

    @property
    def _obj(self) -> RDMDraft: ...

class ParentCommunitiesExpandableField(ExpandableField):
    def ghost_record(self, value: dict[str, str]) -> dict[str, Any]: ...
    def system_record(self) -> Any: ...
    def get_value_service(self, value: str) -> tuple[str, CommunityService]: ...
    def pick(self, identity: Identity, resolved_rec: dict[str, Any]) -> dict[str, Any]: ...

class GrantSubjectExpandableField(ExpandableField):
    _system_roles_service: DummyExpandingService

    def __init__(self, *args: Any, **kwargs: Any) -> None: ...
    def ghost_record(self, value: dict[str, str]) -> dict[str, str]: ...
    def system_record(self) -> Any: ...
    def get_value_service(self, value: dict[str, str]) -> tuple[str, UsersService]: ...
    def pick(self, identity: Identity, resolved_rec: dict[str, Any]) -> dict[str, Any]: ...

class RDMRecordList(RecordList):
    @property
    def hits(self) -> Iterator[_JSON]: ...

class RDMRecordRevisionsList(ServiceListResult):
    _identity: Identity
    _revisions: list[Model]

    def __init__(self, identity: Identity, revisions: list[Model]) -> None: ...
    def to_dict(self) -> list[_JSON]: ...
    def __iter__(self) -> Iterator[Model]: ...
