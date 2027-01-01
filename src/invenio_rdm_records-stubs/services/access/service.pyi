# Written by rpte-stubs. Put changes into stubs.toml, not here. 90760c9179be8f5c
from datetime import datetime
from typing import Any

from flask_babel.speaklater import LazyString
from flask_principal import Identity
from invenio_db.uow import UnitOfWork
from invenio_drafts_resources.services.records import RecordService
from invenio_rdm_records.records.api import RDMParent, RDMRecord
from invenio_rdm_records.records.systemfields.access.grants import Grant
from invenio_rdm_records.secret_links.models import SecretLink
from invenio_rdm_records.services.config import RDMRecordServiceConfig
from invenio_rdm_records.services.result_items import GrantItem, GrantList, SecretLinkItem, SecretLinkList
from invenio_rdm_records.services.results import RDMDraftItem, RDMRecordItem
from invenio_records_resources.services.records.schema import ServiceSchemaWrapper
from invenio_requests.services.requests.results import RequestItem
from marshmallow.schema import Schema

from ..results import GrantSubjectExpandableField

type _JSON = dict[str, Any]

class RecordAccessService(RecordService):
    group_subject_type: str
    _schema_secret_link: ServiceSchemaWrapper
    _schema_grant: ServiceSchemaWrapper
    _schema_grants: ServiceSchemaWrapper
    _schema_request_access: ServiceSchemaWrapper
    _schema_access_settings: ServiceSchemaWrapper
    config: RDMRecordServiceConfig  # type: ignore

    def __init__(self, config: RDMRecordServiceConfig) -> None: ...
    def link_result_item(self, *args: Any, **kwargs: Any) -> SecretLinkItem: ...
    def link_result_list(self, *args: Any, **kwargs: Any) -> SecretLinkList: ...
    def grant_result_item(self, *args: Any, **kwargs: Any) -> GrantItem: ...
    def grants_result_list(self, *args: Any, **kwargs: Any) -> GrantList: ...
    def get_parent_and_record_or_draft(self, _id: str) -> tuple[RDMRecord, RDMParent]: ...
    @property
    def schema_secret_link(self) -> ServiceSchemaWrapper: ...
    @property
    def schema_grant(self) -> ServiceSchemaWrapper: ...
    @property
    def schema_grants(self) -> ServiceSchemaWrapper: ...
    @property
    def schema_request_access(self) -> ServiceSchemaWrapper: ...
    @property
    def schema_access_settings(self) -> ServiceSchemaWrapper: ...
    @property
    def expandable_fields(self) -> list[GrantSubjectExpandableField]: ...
    def _update_record_request(self, record: RDMRecord, uow: UnitOfWork) -> None: ...
    def _validate_secret_link_expires_at(
        self, expires_at: str | None, is_specified: bool = True, secret_link: SecretLink | None = None
    ) -> datetime | None: ...
    def create_secret_link(
        self,
        identity: Identity,
        id_: str,
        data: _JSON,
        links_config: dict[str, type[Schema]] | None = None,
        uow: UnitOfWork | None = None,
    ) -> SecretLinkItem: ...
    def read_all_secret_links(
        self, identity: Identity, id_: str, links_config: dict[str, type[Schema]] | None = None
    ) -> SecretLinkList: ...
    def read_secret_link(
        self, identity: Identity, id_: str, link_id: str, links_config: dict[str, type[Schema]] | None = None
    ) -> SecretLinkItem: ...
    def update_secret_link(
        self,
        identity: Identity,
        id_: str,
        link_id: str,
        data: _JSON,
        links_config: dict[str, type[Schema]] | None = None,
        uow: UnitOfWork | None = None,
    ) -> SecretLinkItem: ...
    def delete_secret_link(
        self,
        identity: Identity,
        id_: str,
        link_id: str,
        links_config: dict[str, type[Schema]] | None = None,
        uow: UnitOfWork | None = None,
    ) -> bool: ...
    def _validate_grant_subject(self, identity: Identity, grant: Grant) -> bool: ...
    def bulk_create_grants(
        self, identity: Identity, id_: str, data: _JSON, expand: bool = False, uow: UnitOfWork | None = None
    ) -> GrantList: ...
    def read_grant(self, identity: Identity, id_: str, grant_id: int, expand: bool = False) -> GrantItem: ...
    def update_grant(
        self,
        identity: Identity,
        id_: str,
        grant_id: int,
        data: _JSON,
        expand: bool = False,
        partial: bool = False,
        uow: UnitOfWork | None = None,
    ) -> GrantItem: ...
    def read_all_grants(self, identity: Identity, id_: str, expand: bool = False) -> GrantList: ...
    def delete_grant(self, identity: Identity, id_: str, grant_id: int, uow: UnitOfWork | None = None) -> bool: ...
    def _exists(self, created_by: dict[str, str], record_id: str, request_type: str) -> dict[str, Any] | None: ...
    def request_access(
        self, identity: Identity, id_: str, data: _JSON, expand: bool = False
    ) -> dict[str, LazyString] | RequestItem: ...
    def create_user_access_request(
        self, identity: Identity, id_: str, data: _JSON, expand: bool = False, uow: UnitOfWork | None = None
    ) -> RequestItem: ...
    def create_guest_access_request_token(
        self, identity: Identity, id_: str, data: _JSON, expand: bool = False, uow: UnitOfWork | None = None
    ) -> dict[str, LazyString]: ...
    def create_guest_access_request(
        self, identity: Identity, token: str, expand: bool = False, uow: UnitOfWork | None = None
    ) -> RequestItem: ...
    def update_access_settings(
        self, identity: Identity, id_: str, data: _JSON, uow: UnitOfWork | None = None
    ) -> RDMRecordItem | RDMDraftItem: ...
    def read_grant_by_subject(
        self, identity: Identity, id_: str, subject_id: str, subject_type: str, expand: bool = False
    ) -> GrantItem: ...
    def read_all_grants_by_subject(
        self, identity: Identity, id_: str, subject_type: str, expand: bool = False
    ) -> GrantList: ...
    def update_grant_by_subject(
        self,
        identity: Identity,
        id_: str,
        subject_id: str,
        subject_type: str,
        data: _JSON,
        expand: bool = False,
        uow: UnitOfWork | None = None,
    ) -> GrantItem: ...
    def delete_grant_by_subject(
        self, identity: Identity, id_: str, subject_id: str, subject_type: str, uow: UnitOfWork | None = None
    ) -> bool: ...
