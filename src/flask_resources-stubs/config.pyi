# Written by rpte-stubs. Put changes into stubs.toml, not here. 2997dced82315189
from _typeshed import Incomplete
from flask_resources.parsers.body import RequestBodyParser
from flask_resources.parsers.schema import MultiDictSchema
from flask_resources.resources import ResourceConfig
from flask_resources.responses import ResponseHandler
from marshmallow.fields import Boolean, Integer, List, String

class ConfigAttrValue:
    config_attr: str

    def __init__(self, config_attr: str) -> None: ...
    def resolve(
        self, config: ResourceConfig | type[ResourceConfig]
    ) -> dict[str, RequestBodyParser | ResponseHandler | Boolean | Integer | String] | str | type[MultiDictSchema]: ...

def resolve_from_conf(
    val: dict[str, Incomplete | RequestBodyParser | ResponseHandler | Integer | List | String] | ConfigAttrValue | str,
    config: ResourceConfig | type[ResourceConfig],
) -> (
    dict[str, Incomplete | RequestBodyParser | ResponseHandler | Boolean | Integer | List | String]
    | str
    | type[MultiDictSchema]
): ...
def from_conf(config_attr: str) -> ConfigAttrValue: ...
