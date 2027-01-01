# Written by rpte-stubs. Put changes into stubs.toml, not here. df6ef4b5a4268517
from invenio_users_resources.services.schemas import UserPreferencesSchema, UserSchema
from marshmallow.fields import Nested

class UserPreferencesNotificationsSchema(UserPreferencesSchema):
    notifications: Nested

class NotificationsUserSchema(UserSchema):
    preferences: Nested
