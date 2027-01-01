# Written by rpte-stubs. Put changes into stubs.toml, not here. a78ec32548527846
from invenio_records.dictutils import dict_lookup as dict_lookup
from invenio_records_resources.records.systemfields.relations import PIDRelation

class RecordRelationLabels:
    relation: PIDRelation
    lookup_key: list[str] | str

    def __init__(self, relation: PIDRelation, lookup_key: list[str] | str) -> None: ...
    def __call__(self, ids: list[str]) -> dict[str, str]: ...
