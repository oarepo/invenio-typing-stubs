# Written by rpte-stubs. Put changes into stubs.toml, not here. 51ae19aa897a8bc9
from invenio_stats.queries import TermsQuery

class Statistics:
    @classmethod
    def _get_query(cls, query_name: str) -> TermsQuery: ...
    @classmethod
    def get_record_stats(cls, recid: str, parent_recid: str) -> dict[str, dict[str, float | int]]: ...
