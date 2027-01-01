# Written by rpte-stubs. Put changes into stubs.toml, not here. 23620fff205684a3
from flask_resources import JSONSerializer as JSONSerializer, ResponseHandler as ResponseHandler
from invenio_db import db as db
from invenio_records.dumpers import SearchDumper as SearchDumper
from invenio_records.dumpers.indexedat import IndexedAtDumperExt as IndexedAtDumperExt
from invenio_records.dumpers.relations import RelationDumperExt as RelationDumperExt
from invenio_records.systemfields import ModelField as ModelField, RelationsField as RelationsField
from invenio_records_resources.factories.factory import RecordTypeFactory as RecordTypeFactory
from invenio_records_resources.records.systemfields import (
    ModelPIDField as ModelPIDField,
    PIDListRelation as PIDListRelation,
)
from invenio_records_resources.resources.records.headers import etag_headers as etag_headers
from invenio_vocabularies.contrib.names.permissions import NamesPermissionPolicy as NamesPermissionPolicy

from ..affiliations.api import Affiliation as Affiliation
from .config import NamesSearchOptions as NamesSearchOptions, service_components as service_components
from .schema import NameSchema as NameSchema

name_relations: RelationsField
record_type: RecordTypeFactory
