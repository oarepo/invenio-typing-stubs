# Written by rpte-stubs. Put changes into stubs.toml, not here. f8182392ae2717d9
from _io import BufferedReader, BytesIO

from _typeshed import Incomplete
from flask_principal import Identity
from invenio_i18n import lazy_gettext as _
from invenio_rdm_records.services.files.service import RDMFileService
from invenio_rdm_records.services.results import RDMDraftItem, RDMRecordItem
from invenio_rdm_records.services.services import RDMRecordService
from invenio_records_resources.services import Service as Service
from invenio_records_resources.services.base.config import ServiceConfig
from invenio_records_resources.services.files.results import FileItem

from ..errors import IdentifierShapeException as IdentifierShapeException

HAS_IMAGEMAGICK: bool
HAS_VIPS: bool

def _flatten_on_white(fp: BytesIO) -> BytesIO: ...

class IIIFService(Service):
    _records_service: RDMRecordService
    config: Incomplete | None  # type: ignore

    def __init__(
        self, config: ServiceConfig | type[ServiceConfig] | None, records_service: RDMRecordService
    ) -> None: ...
    def _iiif_uuid(self, uuid: str) -> tuple[str, str]: ...
    def _iiif_image_uuid(self, uuid: str) -> tuple[str, str, str]: ...
    def file_service(self, type_: str) -> RDMFileService: ...
    def read_record(self, identity: Identity, uuid: str) -> RDMRecordItem | RDMDraftItem: ...
    def _open_image(self, file_: FileItem) -> BufferedReader: ...
    def get_file(self, identity: Identity, uuid: str, key: str | None = None) -> FileItem: ...
    def image_api(
        self, identity: Identity, uuid: str, region: str, size: str, rotation: str, quality: str, image_format: str
    ) -> BytesIO: ...
