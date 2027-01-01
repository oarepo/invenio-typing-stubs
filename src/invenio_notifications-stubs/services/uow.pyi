# Written by rpte-stubs. Put changes into stubs.toml, not here. 94276e8c21e47e30
from invenio_db.uow import UnitOfWork
from invenio_notifications.models import Notification
from invenio_records_resources.services.uow import Operation

class NotificationOp(Operation):
    _notification: Notification

    def __init__(self, notification: Notification) -> None: ...
    def on_post_commit(self, uow: UnitOfWork) -> None: ...
