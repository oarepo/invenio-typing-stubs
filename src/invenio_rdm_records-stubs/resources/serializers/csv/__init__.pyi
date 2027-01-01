# Written by rpte-stubs. Put changes into stubs.toml, not here. cf9184958a1e3be4
from flask_resources.serializers import CSVSerializer

class CSVRecordSerializer(CSVSerializer):
    def __init__(self, **options: bool | list[str]) -> None: ...
