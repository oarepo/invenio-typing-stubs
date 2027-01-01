# Written by rpte-stubs. Put changes into stubs.toml, not here. bcb02d96f68e4ac8
from typing import Any, Callable

from _typeshed import Incomplete
from flask_wtf import FlaskForm
from invenio_i18n import lazy_gettext as _
from invenio_users_resources.models import NotificationPreferencesProxy as NotificationPreferencesProxy
from werkzeug.datastructures.structures import MultiDict
from werkzeug.local import LocalProxy
from wtforms.fields.core import UnboundField

class NotificationsForm(FlaskForm):
    profile_proxy_cls: type[NotificationPreferencesProxy]
    enabled: UnboundField

    def process(
        self,
        formdata: MultiDict | None = None,
        obj: Incomplete | None = None,
        data: dict[str, Any] | None = None,
        extra_filters: dict[str, list[Callable[[Any], Any]]] | None = None,
        **kwargs: Any,
    ) -> None: ...
    def populate_obj(self, user: LocalProxy) -> None: ...
