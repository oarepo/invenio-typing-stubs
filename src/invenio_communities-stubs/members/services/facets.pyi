# Written by rpte-stubs. Put changes into stubs.toml, not here. 86856f8198ff27c2
from invenio_i18n import lazy_gettext as _
from invenio_records_resources.services.records.facets import TermsFacet as TermsFacet

from ...proxies import current_roles as current_roles

role: TermsFacet
status: TermsFacet
visibility: TermsFacet
is_open: TermsFacet
