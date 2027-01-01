# Written by rpte-stubs. Put changes into stubs.toml, not here. 3bab0333f19dc471
from collections.abc import Mapping, Sequence

from invenio_records_resources.records.api import Record
from invenio_records_resources.services.base.components import BaseServiceComponent
from invenio_records_resources.services.base.links import EndpointLink

from ..base import ServiceConfig
from .extractors import ZipExtractor
from .processors import ImageMetadataExtractor, ZipProcessor
from .processors.zip import ZipProcessor
from .results import ContainerItemResult, ContainerListResult, FileItem, FileList
from .schema import FileSchema

class FileServiceConfig(ServiceConfig):
    service_id: str
    record_cls: type[Record] | None
    permission_action_prefix: str
    file_result_item_cls: type[FileItem]
    file_result_list_cls: type[FileList]
    file_result_container_list_cls: type[ContainerListResult]
    file_result_container_item_cls: type[ContainerItemResult]
    file_schema: type[FileSchema]
    max_files_count: int
    file_links_list: dict[str, EndpointLink]
    file_links_item: Mapping[str, EndpointLink]
    container_item_links_item: dict[str, EndpointLink]
    allow_upload: bool
    allow_archive_download: bool
    allow_container: bool
    components: Sequence[type[BaseServiceComponent]]
    file_processors: list[ImageMetadataExtractor | ZipProcessor]
    file_extractors: list[ZipExtractor]
