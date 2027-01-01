# Written by rpte-stubs. Put changes into stubs.toml, not here. c4ea1e875b914d68
from functools import partial

from invenio_records_resources.records.systemfields.entity_reference import (
    MultiReferenceEntityField,
    ReferencedEntityField,
    check_allowed_references as check_allowed_references,
)

EntityReferenceField: partial[ReferencedEntityField]
check_allowed_creators: partial[bool]
check_allowed_receivers: partial[bool]
check_allowed_topics: partial[bool]
check_allowed_reviewers: partial[bool]
MultiEntityReferenceField: partial[MultiReferenceEntityField]
