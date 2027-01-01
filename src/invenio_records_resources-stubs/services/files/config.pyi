# Written by rpte-stubs. Put changes into stubs.toml, not here. 6c28899d0eb670f1
from collections.abc import Mapping, Sequence

from invenio_records.api import Record
from invenio_records_resources.services.base.components import BaseServiceComponent
from invenio_records_resources.services.base.links import EndpointLink
from invenio_records_resources.services.files.processors.base import FileProcessor

from ..base import ServiceConfig as ServiceConfig
from .components import (
    FileContentComponent as FileContentComponent,
    FileMetadataComponent as FileMetadataComponent,
    FileMultipartContentComponent as FileMultipartContentComponent,
    FileProcessorComponent as FileProcessorComponent,
)
from .extractors import ZipExtractor as ZipExtractor
from .processors import ImageMetadataExtractor as ImageMetadataExtractor, ZipProcessor as ZipProcessor
from .processors.zip import ZipProcessor as ZipProcessor
from .results import (
    ContainerItemResult as ContainerItemResult,
    ContainerListResult as ContainerListResult,
    FileItem as FileItem,
    FileList as FileList,
)
from .schema import FileSchema as FileSchema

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
    file_processors: Sequence[FileProcessor]
    file_extractors: list[ZipExtractor]
