# Written by rpte-stubs. Put changes into stubs.toml, not here. 04ada24e3b774ac7
from marshmallow import Schema
from marshmallow.fields import String

class SubjectSchema(Schema):
    pid_value: String
    file_key: String
    permission: String

def validate_rat(token: str) -> tuple[int, dict[str, str]]: ...
