# Written by rpte-stubs. Put changes into stubs.toml, not here. 9648e486efff1a4c
from invenio_users_resources.services.schemas import (
    NotificationPreferences as NotificationPreferences,
    UserPreferencesSchema as UserPreferencesSchema,
    UserSchema as UserSchema,
)
from marshmallow.fields import Nested

class UserPreferencesNotificationsSchema(UserPreferencesSchema):
    notifications: Nested

class NotificationsUserSchema(UserSchema):
    preferences: Nested
