# Written by rpte-stubs. Put changes into stubs.toml, not here. daae47658b0bce86
from invenio_communities.communities.records.models import CommunityFileMetadata, CommunityMetadata
from invenio_communities.communities.records.systemfields.children import ChildrenField as ChildrenField
from invenio_communities.communities.records.systemfields.is_verified import IsVerifiedField as IsVerifiedField
from invenio_records.dumpers import SearchDumper as SearchDumper
from invenio_records.dumpers.relations import RelationDumperExt as RelationDumperExt
from invenio_records.systemfields import (
    ConstantField as ConstantField,
    DictField as DictField,
    ModelField as ModelField,
)
from invenio_records.systemfields.relations import MultiRelationsField as MultiRelationsField
from invenio_records_resources.records.api import FileRecord as FileRecord, Record as Record
from invenio_records_resources.records.systemfields import (
    FilesField as FilesField,
    IndexField as IndexField,
    PIDListRelation as PIDListRelation,
    PIDNestedListRelation as PIDNestedListRelation,
    PIDRelation as PIDRelation,
)
from invenio_vocabularies.contrib.affiliations.api import Affiliation as Affiliation
from invenio_vocabularies.contrib.awards.api import Award as Award
from invenio_vocabularies.contrib.funders.api import Funder as Funder
from invenio_vocabularies.contrib.subjects.api import Subject as Subject
from invenio_vocabularies.records.api import Vocabulary as Vocabulary
from invenio_vocabularies.records.systemfields.relations import CustomFieldsRelation as CustomFieldsRelation

from ..dumpers.featured import FeaturedDumperExt as FeaturedDumperExt
from . import models as models
from .systemfields.access import CommunityAccessField as CommunityAccessField
from .systemfields.deletion_status import CommunityDeletionStatusField as CommunityDeletionStatusField
from .systemfields.parent_community import ParentCommunityField as ParentCommunityField
from .systemfields.pidslug import PIDSlugField as PIDSlugField
from .systemfields.tombstone import TombstoneField as TombstoneField

class CommunityFile(FileRecord):
    model_cls: type[CommunityFileMetadata]
    record_cls: type[Community]

class Community(Record):
    id: ModelField
    slug: ModelField
    pid: PIDSlugField
    parent: ParentCommunityField
    children: ChildrenField
    schema: ConstantField
    model_cls: type[CommunityMetadata]
    dumper: SearchDumper
    index: IndexField
    access: CommunityAccessField
    custom_fields: DictField
    theme: DictField
    bucket_id: ModelField
    bucket: ModelField
    files: FilesField
    relations: MultiRelationsField
    is_verified: IsVerifiedField
    deletion_status: CommunityDeletionStatusField
    tombstone: TombstoneField
