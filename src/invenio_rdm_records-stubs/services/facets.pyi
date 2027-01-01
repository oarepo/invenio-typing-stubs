# Written by rpte-stubs. Put changes into stubs.toml, not here. ff337a677ee0f624
from invenio_i18n import lazy_gettext as _
from invenio_records_resources.services.records.facets import (
    CombinedTermsFacet as CombinedTermsFacet,
    DateFacet as DateFacet,
    NestedTermsFacet as NestedTermsFacet,
    TermsFacet as TermsFacet,
)
from invenio_vocabularies.contrib.subjects import SubjectsLabels as SubjectsLabels
from invenio_vocabularies.records.models import VocabularyScheme as VocabularyScheme
from invenio_vocabularies.services.facets import VocabularyLabels as VocabularyLabels

from ..records.dumpers.combined_subjects import SPLITCHAR as SPLITCHAR
from ..records.systemfields.access.field.record import AccessStatusEnum as AccessStatusEnum

access_status: TermsFacet
is_published: TermsFacet
filetype: TermsFacet
language: TermsFacet
resource_type: NestedTermsFacet
subject: TermsFacet

def get_subject_schemes() -> list[str]: ...

subject_combined: CombinedTermsFacet
publication_date: DateFacet
