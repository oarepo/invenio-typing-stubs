# Written by rpte-stubs. Put changes into stubs.toml, not here. 25d5750ccef42564
from typing import Any

from marshmallow import Schema
from marshmallow.fields import Constant, Method, String

type _JSON = dict[str, Any]

PROFILE_URL: str

class DataPackageSchema(Schema):
    profile: Constant
    id: String
    name: String
    title: String
    description: String
    version: String
    created: String
    homepage: String
    keywords: Method
    resources: Method
    licenses: Method
    contributors: Method

    def get_keywords(self, obj: _JSON) -> list[str]: ...
    def get_resources(self, obj: _JSON) -> list[dict[str, int | str]]: ...
    def get_licenses(self, obj: _JSON) -> list[dict[str, str]]: ...
    def get_contributors(self, obj: _JSON) -> list[dict[str, Any]]: ...
