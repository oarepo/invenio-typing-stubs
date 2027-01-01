# Written by rpte-stubs. Put changes into stubs.toml, not here. 4efa32f17efdf1ad
from flask_resources import (
    BaseListSchema as BaseListSchema,
    JSONSerializer as JSONSerializer,
    MarshmallowSerializer as MarshmallowSerializer,
)
from invenio_communities.communities.resources.ui_schema import UICommunitySchema as UICommunitySchema

class UICommunityJSONSerializer(MarshmallowSerializer):
    def __init__(self) -> None: ...
