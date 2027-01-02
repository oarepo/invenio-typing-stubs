# Written by rpte-stubs. Put changes into stubs.toml, not here. 25706405a94162d5
from typing import Self, overload, type_check_only

from invenio_access.permissions import system_user_id as system_user_id
from invenio_communities.records.records.systemfields import CommunitiesField as CommunitiesField
from invenio_db import db as db
from invenio_drafts_resources.records import Draft as Draft, Record as Record
from invenio_drafts_resources.records.api import ParentRecord as ParentRecordBase
from invenio_drafts_resources.records.systemfields.parent import ParentField
from invenio_drafts_resources.services.records.components.media_files import (
    MediaFilesAttrConfig as MediaFilesAttrConfig,
)
from invenio_pidstore.models import PIDStatus as PIDStatus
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
from invenio_rdm_records.records.systemfields.deletion_status import (
    RecordDeletionStatusEnum as RecordDeletionStatusEnum,
)
from invenio_rdm_records.services.errors import ReviewStateError as ReviewStateError
from invenio_records.dumpers.relations import RelationDumperExt as RelationDumperExt
from invenio_records.systemfields import (
    ConstantField as ConstantField,
    DictField as DictField,
    ModelField as ModelField,
)
from invenio_records.systemfields.relatedmodelfield import RelatedModelFieldContext
from invenio_records.systemfields.relations import MultiRelationsField as MultiRelationsField
from invenio_records_resources.records.api import FileRecord as FileRecord
from invenio_records_resources.records.dumpers import CustomFieldsDumperExt as CustomFieldsDumperExt
from invenio_records_resources.records.systemfields import (
    FilesField as FilesField,
    IndexField as IndexField,
    PIDListRelation as PIDListRelation,
    PIDNestedListRelation as PIDNestedListRelation,
    PIDRelation as PIDRelation,
    PIDStatusCheckField as PIDStatusCheckField,
)
from invenio_requests.records.api import Request as Request
from invenio_requests.records.dumpers import CalculatedFieldDumperExt as CalculatedFieldDumperExt
from invenio_requests.records.systemfields.relatedrecord import AttrProxy, RelatedRecord as RelatedRecord
from invenio_vocabularies.contrib.affiliations.api import Affiliation as Affiliation
from invenio_vocabularies.contrib.awards.api import Award as Award
from invenio_vocabularies.contrib.funders.api import Funder as Funder
from invenio_vocabularies.contrib.subjects.api import Subject as Subject
from invenio_vocabularies.records.api import Vocabulary as Vocabulary
from invenio_vocabularies.records.systemfields.relations import CustomFieldsRelation as CustomFieldsRelation

from . import models as models
from .dumpers import (
    CombinedSubjectsDumperExt as CombinedSubjectsDumperExt,
    EDTFDumperExt as EDTFDumperExt,
    EDTFListDumperExt as EDTFListDumperExt,
    GrantTokensDumperExt as GrantTokensDumperExt,
    SearchDumper as SearchDumper,
    StatisticsDumperExt as StatisticsDumperExt,
    SubjectHierarchyDumperExt as SubjectHierarchyDumperExt,
)
from .systemfields import (
    HasDraftCheckField as HasDraftCheckField,
    IsVerifiedField as IsVerifiedField,
    ParentRecordAccessField as ParentRecordAccessField,
    RecordAccessField as RecordAccessField,
    RecordDeletionStatusField as RecordDeletionStatusField,
    RecordStatisticsField as RecordStatisticsField,
    TombstoneField as TombstoneField,
)
from .systemfields.access.protection import Visibility as Visibility
from .systemfields.draft_status import DraftStatus as DraftStatus

@type_check_only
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
