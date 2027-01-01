# Written by rpte-stubs. Put changes into stubs.toml, not here. c6ecb3f18e311486
from invenio_db.uow import UnitOfWork
from invenio_notifications.models import Notification
from invenio_records_resources.services.uow import Operation as Operation

from ..tasks import broadcast_notification as broadcast_notification

class NotificationOp(Operation):
    _notification: Notification

    def __init__(self, notification: Notification) -> None: ...
    def on_post_commit(self, uow: UnitOfWork) -> None: ...
