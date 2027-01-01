# Written by rpte-stubs. Put changes into stubs.toml, not here. c1f87d5f1b06fe6e
from .ext import InvenioNotifications
from .proxies import current_notifications, current_notifications_manager

__version__: str

__all__ = ("__version__", "current_notifications", "current_notifications_manager", "InvenioNotifications")
