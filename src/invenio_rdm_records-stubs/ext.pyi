# Written by rpte-stubs. Put changes into stubs.toml, not here. 4733cfd96a8aaa7e
from typing import type_check_only

from flask.app import Flask as _Flask
from flask.blueprints import Blueprint as _Blueprint
from flask_principal import Identity, identity_loaded
from invenio_collections.resources.resource import CollectionsResource
from invenio_collections.services.service import CollectionsService
from invenio_files_rest.app import Flask
from invenio_records_resources.resources.files import FileResource

from .oaiserver.resources.resources import OAIPMHServerResource
from .oaiserver.services.config import OAIPMHServerServiceConfig
from .oaiserver.services.services import OAIPMHServerService
from .resources import (
    IIIFResource,
    RDMCommunityRecordsResource,
    RDMGrantsAccessResource,
    RDMParentGrantsResource,
    RDMParentRecordLinksResource,
    RDMRecordResource,
)
from .resources.resources import RDMRecordCommunitiesResource, RDMRecordRequestsResource
from .services import (
    CommunityRecordsService,
    IIIFService,
    RDMCommunityRecordsConfig,
    RDMFileDraftServiceConfig,
    RDMFileRecordServiceConfig,
    RDMRecordCommunitiesConfig,
    RDMRecordRequestsConfig,
    RDMRecordService,
    RDMRecordServiceConfig,
    RecordRequestsService,
)
from .services.communities.service import RecordCommunitiesService
from .services.community_inclusion.service import CommunityInclusionService
from .services.config import (
    RDMMediaFileDraftServiceConfig,
    RDMMediaFileRecordServiceConfig,
    RDMRecordMediaFilesServiceConfig,
)
from .services.storage.service import StorageService

@identity_loaded.connect
def on_identity_loaded(_: Flask, identity: Identity) -> None: ...

blueprint: _Blueprint

@type_check_only
class _ServiceConfigs:
    record: RDMRecordServiceConfig
    record_with_media_files: RDMRecordMediaFilesServiceConfig
    file: RDMFileRecordServiceConfig
    file_draft: RDMFileDraftServiceConfig
    media_file: RDMMediaFileRecordServiceConfig
    media_file_draft: RDMMediaFileDraftServiceConfig
    oaipmh_server: type[OAIPMHServerServiceConfig]
    record_communities: RDMRecordCommunitiesConfig
    community_records: RDMCommunityRecordsConfig
    record_requests: RDMRecordRequestsConfig

class InvenioRDMRecords(object):
    records_service: RDMRecordService
    storage_service: StorageService
    records_media_files_service: RDMRecordService
    iiif_service: IIIFService
    record_communities_service: RecordCommunitiesService
    community_records_service: CommunityRecordsService
    community_inclusion_service: CommunityInclusionService
    record_requests_service: RecordRequestsService
    oaipmh_server_service: OAIPMHServerService
    community_collections_service: CollectionsService
    records_resource: RDMRecordResource
    record_files_resource: FileResource
    draft_files_resource: FileResource
    record_media_files_resource: FileResource
    draft_media_files_resource: FileResource
    parent_record_links_resource: RDMParentRecordLinksResource
    parent_grants_resource: RDMParentGrantsResource
    grant_user_access_resource: RDMGrantsAccessResource
    grant_group_access_resource: RDMGrantsAccessResource
    record_communities_resource: RDMRecordCommunitiesResource
    record_requests_resource: RDMRecordRequestsResource
    community_records_resource: RDMCommunityRecordsResource
    oaipmh_server_resource: OAIPMHServerResource
    iiif_resource: IIIFResource
    community_collections_resource: CollectionsResource

    def __init__(self, app: _Flask | None = None) -> None: ...
    def init_app(self, app: _Flask) -> None: ...
    def init_config(self, app: _Flask) -> None: ...
    def service_configs(self, app: _Flask) -> type[_ServiceConfigs]: ...
    def init_services(self, app: _Flask) -> None: ...
    def init_resource(self, app: _Flask) -> None: ...
    def fix_datacite_configs(self, app: _Flask) -> None: ...

def init_menu(app: _Flask) -> None: ...
def finalize_app(app: _Flask) -> None: ...
def api_finalize_app(app: _Flask) -> None: ...
def init(app: _Flask) -> None: ...
