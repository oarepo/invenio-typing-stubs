# Written by rpte-stubs. Put changes into stubs.toml, not here. 1ef92c683ba9ffe4
from collections.abc import Generator, Iterator
from typing import Any, Never

from flask_principal import Identity
from flask_sqlalchemy.model import Model
from invenio_communities.communities.services.service import CommunityService
from invenio_rdm_records.records.api import RDMDraft, RDMRecord
from invenio_records_resources.services.base.results import ServiceListResult
from invenio_records_resources.services.records.results import ExpandableField, RecordItem, RecordList
from invenio_users_resources.services.users.service import UsersService

from .dummy import DummyExpandingService

type _JSON = dict[str, Any]

class RDMRecordItem(RecordItem):
    _record: RDMRecord

    @property
    def _obj(self) -> RDMRecord: ...

class RDMDraftItem(RecordItem):
    _record: RDMDraft

    @property
    def _obj(self) -> RDMDraft: ...

class ParentCommunitiesExpandableField(ExpandableField):
    def ghost_record(self, value: dict[str, str]) -> dict[str, Any]: ...
    def system_record(self) -> Never: ...
    def get_value_service(self, value: str) -> tuple[str, CommunityService]: ...
    def pick(self, identity: Identity, resolved_rec: dict[str, Any]) -> dict[str, Any]: ...

class GrantSubjectExpandableField(ExpandableField):
    _system_roles_service: DummyExpandingService

    def __init__(self, *args: Any, **kwargs: Any) -> None: ...
    def ghost_record(self, value: dict[str, str]) -> dict[str, str]: ...
    def system_record(self) -> Never: ...
    def get_value_service(self, value: dict[str, str]) -> tuple[str, UsersService]: ...
    def pick(self, identity: Identity, resolved_rec: dict[str, Any]) -> dict[str, Any]: ...

class RDMRecordList(RecordList):
    @property
    def hits(self) -> Generator[_JSON, None, None]: ...

class RDMRecordRevisionsList(ServiceListResult):
    _identity: Identity
    _revisions: list[Model]

    def __init__(self, identity: Identity, revisions: list[Model]) -> None: ...
    def to_dict(self) -> _JSON: ...
    def __iter__(self) -> Iterator[Model]: ...
