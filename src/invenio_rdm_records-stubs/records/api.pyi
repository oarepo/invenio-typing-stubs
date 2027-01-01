# Written by rpte-stubs. Put changes into stubs.toml, not here. 4d2b25a6cf490ad9
from typing import Self, overload

from invenio_communities.records.records.systemfields import CommunitiesField
from invenio_drafts_resources.records import Draft, Record
from invenio_drafts_resources.records.api import ParentRecord as ParentRecordBase
from invenio_drafts_resources.records.systemfields.parent import ParentField
from invenio_rdm_records.records.models import (
    RDMDraftMetadata,
    RDMFileDraftMetadata,
    RDMFileRecordMetadata,
    RDMMediaFileDraftMetadata,
    RDMMediaFileRecordMetadata,
    RDMParentMetadata,
    RDMRecordMetadata,
    RDMVersionsState,
)
from invenio_records.systemfields import ConstantField, DictField, ModelField
from invenio_records.systemfields.relatedmodelfield import RelatedModelFieldContext
from invenio_records.systemfields.relations import MultiRelationsField
from invenio_records_resources.records.api import FileRecord
from invenio_records_resources.records.systemfields import FilesField, IndexField, PIDStatusCheckField
from invenio_requests.records.systemfields.relatedrecord import AttrProxy, RelatedRecord

from .dumpers import SearchDumper
from .systemfields import (
    HasDraftCheckField,
    IsVerifiedField,
    ParentRecordAccessField,
    RecordAccessField,
    RecordDeletionStatusField,
    RecordStatisticsField,
    TombstoneField,
)
from .systemfields.draft_status import DraftStatus

class _RDMParentField(ParentField):
    @overload
    def __get__(self, record: None, owner: type | None = None) -> RelatedModelFieldContext: ...
    @overload
    def __get__(self, record: object, owner: type | None = None) -> RDMParent: ...

class RDMParent(ParentRecordBase):
    model_cls: type[RDMParentMetadata]
    dumper: SearchDumper
    schema: ConstantField
    access: ParentRecordAccessField
    review: RelatedRecord
    communities: CommunitiesField
    permission_flags: DictField
    pids: DictField
    is_verified: IsVerifiedField

class CommonFieldsMixin:
    versions_model_cls: type[RDMVersionsState]
    parent_record_cls: type[RDMParent]
    schema: ConstantField
    dumper: SearchDumper
    relations: MultiRelationsField
    bucket_id: ModelField
    bucket: ModelField
    media_bucket_id: ModelField
    media_bucket: ModelField
    access: RecordAccessField
    is_published: PIDStatusCheckField
    pids: DictField
    custom_fields: DictField
    review: RelatedRecord

    def get_review(self) -> AttrProxy | None: ...

class RDMFileDraft(FileRecord):
    model_cls: type[RDMFileDraftMetadata]
    record_cls: type[RDMDraft]

class RDMMediaFileDraft(FileRecord):
    model_cls: type[RDMMediaFileDraftMetadata]
    record_cls: type[RDMDraftMediaFiles]
    processor: DictField

def get_files_quota(record: RDMDraft | None = None) -> dict[str, int]: ...

get_quota = get_files_quota

def get_media_files_quota(record: RDMDraft | None = None) -> dict[str, int]: ...

class RDMDraft(CommonFieldsMixin, Draft):
    model_cls: type[RDMDraftMetadata]
    index: IndexField
    files: FilesField
    media_files: FilesField
    has_draft: HasDraftCheckField
    status: DraftStatus
    parent: _RDMParentField  # type: ignore

class RDMDraftMediaFiles(RDMDraft):
    files: FilesField

class RDMFileRecord(FileRecord):
    model_cls: type[RDMFileRecordMetadata]
    record_cls: type[RDMRecord]

class RDMMediaFileRecord(FileRecord):
    model_cls: type[RDMMediaFileRecordMetadata]
    record_cls: type[RDMRecordMediaFiles]
    processor: DictField

class RDMRecord(CommonFieldsMixin, Record):
    model_cls: type[RDMRecordMetadata]
    index: IndexField
    files: FilesField
    media_files: FilesField
    has_draft: HasDraftCheckField
    status: DraftStatus
    stats: RecordStatisticsField
    deletion_status: RecordDeletionStatusField
    tombstone: TombstoneField
    parent: _RDMParentField  # type: ignore

    @classmethod
    def next_latest_published_record_by_parent(cls, parent: RDMParent) -> Self | None: ...
    @classmethod
    def get_latest_published_by_parent(cls, parent: RDMParent) -> RDMRecord | None: ...
    @classmethod
    def get_previous_published_by_parent(cls, parent: RDMParent) -> RDMRecord | None: ...

class RDMRecordMediaFiles(RDMRecord):
    files: FilesField
