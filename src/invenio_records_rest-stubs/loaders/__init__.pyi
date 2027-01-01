# Written by rpte-stubs. Put changes into stubs.toml, not here. cc74066d764d0dd8
from collections.abc import Callable

from invenio_rest.serializer import MarshmalDict

from ..schemas import RecordMetadataSchemaJSONV1 as RecordMetadataSchemaJSONV1, RecordSchemaJSONV1 as RecordSchemaJSONV1
from .marshmallow import json_patch_loader, marshmallow_loader as marshmallow_loader

json_v1: Callable[[], MarshmalDict]

json_patch_v1 = json_patch_loader

json_pid_checker: Callable[[], MarshmalDict]

__all__ = ("json_v1", "json_patch_loader", "json_pid_checker")
