# Written by rpte-stubs. Put changes into stubs.toml, not here. 567c668c1edbb6b7
from flask_resources import JSONSerializer as JSONSerializer, ResponseHandler as ResponseHandler
from invenio_db import db as db
from invenio_records.dumpers import SearchDumper as SearchDumper
from invenio_records.dumpers.indexedat import IndexedAtDumperExt as IndexedAtDumperExt
from invenio_records_resources.factories.factory import RecordTypeFactory as RecordTypeFactory
from invenio_records_resources.records.systemfields import ModelPIDField as ModelPIDField
from invenio_records_resources.resources.records.headers import etag_headers as etag_headers
from invenio_vocabularies.services.permissions import PermissionPolicy as PermissionPolicy

from .config import AffiliationsSearchOptions as AffiliationsSearchOptions, service_components as service_components
from .schema import AffiliationSchema as AffiliationSchema

record_type: RecordTypeFactory
