# Written by rpte-stubs. Put changes into stubs.toml, not here. a4b3498adec11287
from flask_resources.serializers import CSVSerializer as CSVSerializer

class CSVRecordSerializer(CSVSerializer):
    def __init__(self, **options: bool | list[str]) -> None: ...
