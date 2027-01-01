# Written by rpte-stubs. Put changes into stubs.toml, not here. b24b896b15152cb4
from invenio_i18n import lazy_gettext as _
from invenio_jobs.jobs import JobType as JobType
from invenio_rdm_records.services.tasks import update_expired_embargos as update_expired_embargos

update_expired_embargos_cls: type[JobType]
