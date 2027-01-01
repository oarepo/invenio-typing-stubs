# Written by rpte-stubs. Put changes into stubs.toml, not here. cbc3e6550421e8f0
from .base import NotificationBackend
from .email import EmailNotificationBackend

__all__ = ("EmailNotificationBackend", "NotificationBackend")
