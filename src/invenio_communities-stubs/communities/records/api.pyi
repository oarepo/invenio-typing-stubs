# Written by rpte-stubs. Put changes into stubs.toml, not here. 49f1d74f468927e4
from invenio_communities.communities.records.models import CommunityFileMetadata, CommunityMetadata
from invenio_communities.communities.records.systemfields.children import ChildrenField
from invenio_communities.communities.records.systemfields.is_verified import IsVerifiedField
from invenio_records.dumpers import SearchDumper
from invenio_records.systemfields import ConstantField, DictField, ModelField
from invenio_records.systemfields.relations import MultiRelationsField
from invenio_records_resources.records.api import FileRecord, Record
from invenio_records_resources.records.systemfields import FilesField, IndexField

from .systemfields.access import CommunityAccessField
from .systemfields.deletion_status import CommunityDeletionStatusField
from .systemfields.parent_community import ParentCommunityField
from .systemfields.pidslug import PIDSlugField
from .systemfields.tombstone import TombstoneField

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
