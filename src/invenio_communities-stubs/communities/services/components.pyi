# Written by rpte-stubs. Put changes into stubs.toml, not here. 1af31dfb283d24e5
from typing import Any

from flask_principal import Identity
from invenio_communities.communities.records.api import Community
from invenio_communities.communities.services.service import CommunityService
from invenio_oaiserver.models import OAISet
from invenio_records_resources.services.records.components import ServiceComponent

type _JSON = dict[str, Any]

class PIDComponent(ServiceComponent):
    service: CommunityService  # type: ignore

    def set_slug(self, record: Community, slug: str) -> None: ...
    def create(
        self, identity: Identity, record: Community | None = None, data: _JSON | None = None, **kwargs: Any
    ) -> None: ...
    def update(
        self, identity: Identity, record: Community | None = None, data: _JSON | None = None, **kwargs: Any
    ) -> None: ...
    def rename(
        self, identity: Identity, record: Community | None = None, data: _JSON | None = None, **kwargs: Any
    ) -> None: ...

class CommunityAccessComponent(ServiceComponent):
    service: CommunityService  # type: ignore

    def _populate_access_and_validate(
        self, identity: Identity, data: _JSON, record: Community, **kwargs: Any
    ) -> None: ...
    def create(
        self, identity: Identity, data: _JSON | None = None, record: Community | None = None, **kwargs: Any
    ) -> None: ...
    def update(
        self, identity: Identity, data: _JSON | None = None, record: Community | None = None, **kwargs: Any
    ) -> None: ...

class OwnershipComponent(ServiceComponent):
    service: CommunityService  # type: ignore

    def create(
        self, identity: Identity, data: _JSON | None = None, record: Community | None = None, **kwargs: Any
    ) -> None: ...

class FeaturedCommunityComponent(ServiceComponent):
    service: CommunityService  # type: ignore

    def featured_create(
        self, identity: Identity, data: _JSON | None = None, record: Community | None = None, **kwargs: Any
    ) -> None: ...

class OAISetComponent(ServiceComponent):
    service: CommunityService  # type: ignore

    def _retrieve_set(self, slug: str) -> OAISet: ...
    def _create_set_spec(self, community_slug: str) -> str: ...
    def _create_set_description(self, community_title: str) -> str: ...
    def _create_set_from_community(self, record: Community) -> OAISet: ...
    def create(
        self, identity: Identity, data: _JSON | None = None, record: Community | None = None, **kwargs: Any
    ) -> None: ...
    def delete(
        self, identity: Identity, data: _JSON | None = None, record: Community | None = None, **kwargs: Any
    ) -> None: ...
    def update(
        self, identity: Identity, data: _JSON | None = None, record: Community | None = None, **kwargs: Any
    ) -> None: ...
    def rename(
        self,
        identity: Identity,
        record: Community | None = None,
        data: _JSON | None = None,
        old_slug: str | None = None,
        **kwargs: Any,
    ) -> None: ...

class CustomFieldsComponent(ServiceComponent):
    service: CommunityService  # type: ignore

    def create(
        self,
        identity: Identity,
        data: _JSON | None = None,
        record: Community | None = None,
        errors: list[dict[str, Any]] | None = None,
        **kwargs: Any,
    ) -> None: ...
    def update(
        self, identity: Identity, data: _JSON | None = None, record: Community | None = None, **kwargs: Any
    ) -> None: ...

class CommunityDeletionComponent(ServiceComponent):
    service: CommunityService  # type: ignore

    def delete(
        self, identity: Identity, data: _JSON | None = None, record: Community | None = None, **kwargs: Any
    ) -> None: ...
    def update_tombstone(
        self, identity: Identity, data: _JSON | None = None, record: Community | None = None, **kwargs: Any
    ) -> None: ...
    def restore(
        self, identity: Identity, data: _JSON | None = None, record: Community | None = None, **kwargs: Any
    ) -> None: ...
    def mark(
        self, identity: Identity, data: _JSON | None = None, record: Community | None = None, **kwargs: Any
    ) -> None: ...
    def unmark(
        self, identity: Identity, data: _JSON | None = None, record: Community | None = None, **kwargs: Any
    ) -> None: ...

class CommunityThemeComponent(ServiceComponent):
    service: CommunityService  # type: ignore

    def create(
        self, identity: Identity, data: _JSON | None = None, record: Community | None = None, **kwargs: Any
    ) -> None: ...
    def update(
        self,
        identity: Identity,
        data: _JSON | None = None,
        record: Community | None = None,
        errors: list[dict[str, Any]] | None = None,
        **kwargs: Any,
    ) -> None: ...

class CommunityParentComponent(ServiceComponent):
    service: CommunityService  # type: ignore

    def _validate_and_get_parent(self, parent_data: dict[str, str], child: Community) -> Community: ...
    def create(
        self, identity: Identity, data: _JSON | None = None, record: Community | None = None, **kwargs: Any
    ) -> None: ...
    def update(
        self, identity: Identity, data: _JSON | None = None, record: Community | None = None, **kwargs: Any
    ) -> None: ...

class ChildrenComponent(ServiceComponent):
    service: CommunityService  # type: ignore

    def _populate_and_validate(self, identity: Identity, data: _JSON, record: Community, **kwargs: Any) -> None: ...
    def create(
        self, identity: Identity, data: _JSON | None = None, record: Community | None = None, **kwargs: Any
    ) -> None: ...
    def update(
        self, identity: Identity, data: _JSON | None = None, record: Community | None = None, **kwargs: Any
    ) -> None: ...

DefaultCommunityComponents: list[type[ServiceComponent]]
