# Written by rpte-stubs. Put changes into stubs.toml, not here. 47b308c0a47f9962
from invenio_records_resources.records.systemfields.relations import PIDRelation

class RecordRelationLabels:
    relation: PIDRelation
    lookup_key: list[str] | str

    def __init__(self, relation: PIDRelation, lookup_key: list[str] | str) -> None: ...
    def __call__(self, ids: list[str]) -> dict[str, str]: ...
