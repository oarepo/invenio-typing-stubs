# Written by rpte-stubs. Put changes into stubs.toml, not here. 8171f062ca3f1daf
from invenio_stats.proxies import current_stats as current_stats
from invenio_stats.queries import TermsQuery

class Statistics:
    @classmethod
    def _get_query(cls, query_name: str) -> TermsQuery: ...
    @classmethod
    def get_record_stats(cls, recid: str, parent_recid: str) -> dict[str, dict[str, float | int]]: ...
