# Written by rpte-stubs. Put changes into stubs.toml, not here. 835f525a790d9e79
from functools import partial

from invenio_records_resources.records.systemfields.entity_reference import (
    MultiReferenceEntityField as MultiReferenceEntityField,
    ReferencedEntityField as ReferencedEntityField,
    check_allowed_references as check_allowed_references,
)

from ...resolvers.registry import ResolverRegistry as ResolverRegistry

EntityReferenceField: partial[ReferencedEntityField]
check_allowed_creators: partial[bool]
check_allowed_receivers: partial[bool]
check_allowed_topics: partial[bool]
check_allowed_reviewers: partial[bool]
MultiEntityReferenceField: partial[MultiReferenceEntityField]
