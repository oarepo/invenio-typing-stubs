# Written by rpte-stubs. Put changes into stubs.toml, not here. 30780e25801df652
from flask_resources import JSONSerializer as JSONSerializer, ResponseHandler as ResponseHandler
from invenio_records.dumpers import SearchDumper as SearchDumper
from invenio_records.dumpers.indexedat import IndexedAtDumperExt as IndexedAtDumperExt
from invenio_records_resources.factories.factory import RecordTypeFactory as RecordTypeFactory
from invenio_records_resources.resources.records.headers import etag_headers as etag_headers

from ...records.pidprovider import PIDProviderFactory as PIDProviderFactory
from ...records.systemfields import BaseVocabularyPIDFieldContext as BaseVocabularyPIDFieldContext
from ...services.permissions import PermissionPolicy as PermissionPolicy
from .config import SubjectsSearchOptions as SubjectsSearchOptions, service_components as service_components
from .schema import SubjectSchema as SubjectSchema

record_type: RecordTypeFactory
