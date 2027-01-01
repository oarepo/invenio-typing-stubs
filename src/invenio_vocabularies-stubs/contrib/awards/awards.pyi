# Written by rpte-stubs. Put changes into stubs.toml, not here. 7da3f0a49744753b
from flask_resources import (
    BaseListSchema as BaseListSchema,
    JSONSerializer as JSONSerializer,
    MarshmallowSerializer as MarshmallowSerializer,
    ResponseHandler as ResponseHandler,
)
from invenio_db import db as db
from invenio_records.dumpers import SearchDumper as SearchDumper
from invenio_records.dumpers.indexedat import IndexedAtDumperExt as IndexedAtDumperExt
from invenio_records.dumpers.relations import RelationDumperExt as RelationDumperExt
from invenio_records.systemfields import MultiRelationsField as MultiRelationsField
from invenio_records_resources.factories.factory import RecordTypeFactory as RecordTypeFactory
from invenio_records_resources.records.systemfields import (
    ModelPIDField as ModelPIDField,
    PIDListRelation as PIDListRelation,
    PIDRelation as PIDRelation,
)
from invenio_records_resources.resources.records.headers import etag_headers as etag_headers
from invenio_vocabularies.services.permissions import PermissionPolicy as PermissionPolicy

from ..affiliations.api import Affiliation as Affiliation
from ..funders.api import Funder as Funder
from ..subjects.api import Subject as Subject
from .config import AwardsSearchOptions as AwardsSearchOptions, service_components as service_components
from .schema import AwardSchema as AwardSchema
from .serializer import AwardL10NItemSchema as AwardL10NItemSchema

award_relations: MultiRelationsField
record_type: RecordTypeFactory
