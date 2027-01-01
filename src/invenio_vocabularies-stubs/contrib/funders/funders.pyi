# Written by rpte-stubs. Put changes into stubs.toml, not here. 6029e0ff69277502
from flask_resources import (
    BaseListSchema as BaseListSchema,
    JSONSerializer as JSONSerializer,
    MarshmallowSerializer as MarshmallowSerializer,
    ResponseHandler as ResponseHandler,
)
from invenio_db import db as db
from invenio_records.dumpers import SearchDumper as SearchDumper
from invenio_records.dumpers.indexedat import IndexedAtDumperExt as IndexedAtDumperExt
from invenio_records_resources.factories.factory import RecordTypeFactory as RecordTypeFactory
from invenio_records_resources.records.systemfields import ModelPIDField as ModelPIDField
from invenio_records_resources.resources.records.headers import etag_headers as etag_headers
from invenio_vocabularies.services.permissions import PermissionPolicy as PermissionPolicy

from .config import FundersSearchOptions as FundersSearchOptions, service_components as service_components
from .schema import FunderSchema as FunderSchema
from .serializer import FunderL10NItemSchema as FunderL10NItemSchema

record_type: RecordTypeFactory
