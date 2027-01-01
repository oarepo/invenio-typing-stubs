# Written by rpte-stubs. Put changes into stubs.toml, not here. ff74bb0654dd006c
from invenio_records_resources.services.records.facets import (
    CombinedTermsFacet,
    DateFacet,
    NestedTermsFacet,
    TermsFacet,
)

access_status: TermsFacet
is_published: TermsFacet
filetype: TermsFacet
language: TermsFacet
resource_type: NestedTermsFacet
subject: TermsFacet

def get_subject_schemes() -> list[str]: ...

subject_combined: CombinedTermsFacet
publication_date: DateFacet
