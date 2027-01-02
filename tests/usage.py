"""Code as in a typical InvenioRDM application. It is only checked, never run.

test_ty.py expects no message here. A mistake that has to be found is marked with "ty: ignore", and ty reports when
such a comment is not needed.
"""

from collections.abc import Callable, Mapping
from typing import Any

import click
from flask import Blueprint, Flask, Response, current_app, g, render_template
from flask.cli import with_appcontext
from flask_login import current_user, login_required
from flask_principal import Identity, UserNeed
from invenio_access.permissions import system_identity
from invenio_access.utils import get_identity
from invenio_accounts.models import User
from invenio_accounts.proxies import current_datastore
from invenio_communities.proxies import current_communities
from invenio_db import db
from invenio_i18n import lazy_gettext as _
from invenio_jobs.jobs import JobType
from invenio_pidstore.errors import PIDDoesNotExistError
from invenio_pidstore.models import PersistentIdentifier
from invenio_rdm_records.oai import oai_datacite_etree
from invenio_rdm_records.proxies import current_rdm_records, current_rdm_records_service
from invenio_rdm_records.proxies import current_rdm_records_service as rdm_service
from invenio_rdm_records.records.api import RDMDraft, RDMRecord
from invenio_rdm_records.services import RDMRecordServiceConfig
from invenio_rdm_records.services.components import DefaultRecordsComponents
from invenio_rdm_records.services.permissions import RDMRecordPermissionPolicy
from invenio_rdm_records.services.pids.providers import ExternalPIDProvider
from invenio_records.models import RecordMetadataBase
from invenio_records.systemfields import ConstantField, DictField, ModelField, SystemField
from invenio_records_permissions.generators import AnyUser, Generator, SystemProcess
from invenio_records_resources.factories.factory import RecordTypeFactory
from invenio_records_resources.proxies import current_service_registry
from invenio_records_resources.records.api import Record
from invenio_records_resources.records.systemfields import IndexField
from invenio_records_resources.resources import RecordResource, RecordResourceConfig
from invenio_records_resources.services import RecordService, RecordServiceConfig, pagination_links
from invenio_records_resources.services.custom_fields import TextCF
from invenio_records_resources.services.records.components import ServiceComponent
from invenio_records_resources.services.records.facets import TermsFacet
from invenio_records_resources.services.records.results import RecordItem
from invenio_records_resources.services.records.schema import BaseRecordSchema
from invenio_records_resources.services.uow import RecordCommitOp, UnitOfWork, unit_of_work
from invenio_requests.customizations import RequestType, actions
from invenio_requests.proxies import current_requests_service
from invenio_search import current_search, current_search_client
from invenio_search.api import RecordsSearchV2
from invenio_search.engine import dsl
from invenio_vocabularies.contrib.names.api import Name
from invenio_vocabularies.proxies import current_service as vocabulary_service
from invenio_vocabularies.records.api import Vocabulary
from invenio_vocabularies.services.config import VocabularyTypesServiceConfig
from invenio_vocabularies.services.service import VocabularyTypeService
from marshmallow import fields


class MyModel(db.Model, RecordMetadataBase):
    __tablename__ = "my_metadata"


class MyRecord(Record):
    model_cls = MyModel
    schema = ConstantField("$schema", "local://my-v1.0.0.json")
    index = IndexField("my-v1.0.0")
    expires = ModelField()
    extra = DictField("extra", create_if_missing=True)


class OwnerOnly(Generator):
    def needs(self, record=None, **kwargs):
        return [] if record is None else [record.parent.access.owner]

    def query_filter(self, identity=None, **kwargs):
        return dsl.Q("match_all")


class MyPolicy(RDMRecordPermissionPolicy):
    can_read = [AnyUser(), SystemProcess()]
    can_create = [OwnerOnly()]


class MyComponent(ServiceComponent):
    def create(self, identity, data=None, record: Any = None, errors=None, **kwargs):
        record["title"] = (data or {}).get("title")
        self.uow.register(RecordCommitOp(record))


class MySchema(BaseRecordSchema):
    title = fields.String(required=True)


class MyServiceConfig(RecordServiceConfig):
    record_cls = MyRecord
    schema = MySchema
    permission_policy_cls = MyPolicy
    components = [*RecordServiceConfig.components, MyComponent]
    links_search = pagination_links("{+api}/my{?args*}")


class MyService(RecordService):
    @unit_of_work()
    def publish(self, identity: Identity, id_: str, uow=None):
        record = self.record_cls.pid.resolve(id_)
        self.require_permission(identity, "publish", record=record)
        return self.result_item(self, identity, record, links_tpl=self.links_item_tpl)


class MyResourceConfig(RecordResourceConfig):
    blueprint_name = "my"
    url_prefix = "/my"
    routes = {"list": "", "item": "/<pid_value>"}


class MyRdmConfig(RDMRecordServiceConfig):
    components = [*DefaultRecordsComponents, MyComponent]


def use(app: Flask) -> None:
    item = current_rdm_records_service.read(g.identity, "abc")
    title: str = item.data["metadata"]["title"]
    owner = item._record.parent.access.owner
    draft = current_rdm_records_service.create(system_identity, {"metadata": {"title": title}})
    published = current_rdm_records_service.publish(system_identity, draft.id)
    hits = current_rdm_records_service.search(system_identity, params={"q": "x"}, size=10)
    for hit in hits:
        print(hit["id"], hits.total)
    with UnitOfWork(db.session) as uow:
        uow.register(RecordCommitOp(published._record))
        uow.commit()
    r = RDMRecord.pid.resolve("abc")
    print(r.files.enabled, r.pid.pid_value, r.metadata["title"], r.parent.communities.ids, owner)
    RDMDraft.create({})
    db.session.query(MyModel).filter_by(id=1).first()
    svc = MyService(MyServiceConfig)
    VocabularyTypeService(VocabularyTypesServiceConfig()).config = VocabularyTypesServiceConfig()
    IndexField(dsl.Index("my"), search_alias="mine")
    print(svc.schema.load({})[0].get("title"))  # a list only with schema_args={"many": True}
    svc.publish(system_identity, "x")
    RecordResource(MyResourceConfig, svc)
    current_rdm_records.records_service.edit(system_identity, "a")


def set_handlers(handlers: Mapping[type[Exception], Callable[[Exception], Response]]) -> None:
    MyResourceConfig.error_handlers = handlers


def mistakes() -> None:
    current_rdm_records_service.raed(system_identity, "a")  # ty: ignore[missing-attribute]
    current_rdm_records_service.read(system_identity)  # ty: ignore[missing-argument]
    current_rdm_records_service.read("me", "a")  # ty: ignore[invalid-argument-type]


blueprint = Blueprint("x", __name__)


class Accept(actions.AcceptAction):
    log_event = True

    def execute(self, identity: Identity, uow: Any, **kwargs: Any) -> None:
        record = self.request.topic.resolve()
        rdm_service.publish(identity, record.pid.pid_value, uow=uow)
        super().execute(identity, uow, **kwargs)


class MyRequest(RequestType):
    type_id = "mine"
    name = _("Mine")
    creator_can_be_none = False
    allowed_topic_ref_types = ["record"]
    available_actions = {**RequestType.available_actions, "accept": Accept}
    needs_context = {"community_roles": ["owner"]}


class Upper(SystemField):
    def __get__(self, record: Any, owner: Any = None) -> Any:
        return self if record is None else record["title"].upper()


class MyProvider(ExternalPIDProvider):
    def validate(
        self, record: Any, identifier: str | None = None, provider: str | None = None, client: Any = None, **kwargs: Any
    ):
        return True, []


class MyJob(JobType):
    id = "mine"
    title = "Mine"
    description = "Mine"

    @classmethod
    def build_task_arguments(cls, job_obj: Any, since: Any = None, **kwargs: Any) -> dict[str, Any]:
        return {"since": since}


FACETS = {
    "type": {
        "facet": TermsFacet(field="metadata.type", label=_("Type"), value_labels={"a": "A"}),
        "ui": {"field": "type"},
    }
}
RDM_CUSTOM_FIELDS = [TextCF(name="my:field", multiple=True)]


@blueprint.route("/x/<pid>")
@login_required
def view(pid: str) -> str:
    try:
        item: RecordItem = rdm_service.read(get_identity(current_user), pid, expand=True)
    except PIDDoesNotExistError as e:
        return str(e.pid_value)
    data = item.to_dict()
    return render_template("x.html", record=data, links=item.links, files=item._record.files.entries)


@click.command()
@with_appcontext
def cli() -> None:
    user = current_datastore.get_user_by_email("a@example.org")
    u = User.query.filter_by(email="a@example.org").one()
    identity = get_identity(u)
    identity.provides.add(UserNeed(u.id))
    c = current_communities.service.create(identity, {"slug": "x"})
    print(c.id, c.data["slug"], user)
    req = current_requests_service.create(identity, {}, MyRequest, receiver=u, topic=RDMRecord.pid.resolve("x"))
    current_requests_service.execute_action(identity, req.id, "accept", {"payload": {"content": "x"}})
    pid = PersistentIdentifier.get("recid", "x")
    print(pid.object_uuid, pid.is_registered())
    vocabulary_service.read(identity, ("languages", "eng")).to_dict()
    Vocabulary.index.refresh()
    search = RecordsSearchV2(index="x").query("match", title="x").filter(dsl.Q("term", a=1) & ~dsl.Q("match_all"))[:10]
    search.index(rdm_service.config.record_cls.index.search_alias, MyRecord.index.search_alias)
    search.aggs.bucket("types", "terms", field="type").metric("newest", "max", field="created")
    print(search.with_preference_param().execute().hits.total, [hit.meta.id for hit in search])
    Name.index.refresh()
    current_search_client.indices.refresh(index="x")
    list(current_search.create())
    for rid in db.session.query(RDMRecord.model_cls.id).filter(RDMRecord.model_cls.is_deleted.is_(False)):
        rdm_service.indexer.index_by_id(rid[0])
    assert pid.object_uuid  # None for a PID that is only reserved
    record = RDMRecord.get_record(pid.object_uuid)
    record.metadata["title"] = "x"
    record.commit()
    if file := record.files["a"].file:
        file.storage().open()
    current_service_registry.get("files").read_file_metadata(identity, "x", "a")
    print(rdm_service.search(identity, {"q": "x"}).to_dict()["hits"]["total"], current_app.config["X"])
    print(record.parent.access.owned_by.owner_id, record.access.protection.files, oai_datacite_etree(pid, {}))


record_type = RecordTypeFactory("Thing", MySchema)


class ThingService(record_type.service_cls):
    def count(self) -> int:
        return 0
