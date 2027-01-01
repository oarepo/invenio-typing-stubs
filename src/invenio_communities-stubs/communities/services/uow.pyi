# Written by rpte-stubs. Put changes into stubs.toml, not here. 9a186d5cee712794
from invenio_communities.communities.records.models import CommunityFeatured
from invenio_db import db as db
from invenio_db.uow import UnitOfWork
from invenio_records_resources.services.uow import Operation as Operation

class CommunityFeaturedCommitOp(Operation):
    _featured_entry: CommunityFeatured

    def __init__(self, featured_entry: CommunityFeatured) -> None: ...
    def on_register(self, uow: UnitOfWork) -> None: ...

class CommunityFeaturedDeleteOp(Operation):
    _featured_entry: CommunityFeatured

    def __init__(self, featured_entry: CommunityFeatured) -> None: ...
    def on_register(self, uow: UnitOfWork) -> None: ...
