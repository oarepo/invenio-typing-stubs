# Written by rpte-stubs. Put changes into stubs.toml, not here. 1605ec0474c9e7dd
from typing import Any

from invenio_communities.communities.records.models import CommunityFeatured as CommunityFeatured
from invenio_records.api import Record
from invenio_records.dumpers import SearchDumperExt as SearchDumperExt

type _JSON = dict[str, Any]

class FeaturedDumperExt(SearchDumperExt):
    key: str

    def __init__(self, key: str = "featured") -> None: ...
    def dump(self, record: Record, data: _JSON) -> None: ...
    def load(self, data: _JSON, record_cls: type[Record]) -> None: ...
