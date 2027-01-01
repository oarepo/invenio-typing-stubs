# Written by rpte-stubs. Put changes into stubs.toml, not here. 35e14e092262a65d
from typing import Any

import idutils as idutils
from invenio_base import invenio_url_for as invenio_url_for
from invenio_rdm_records.resources.serializers.datacite import DataCite45Schema as DataCite45Schema
from marshmallow.fields import Method
from marshmallow.utils import _Missing

type _JSON = dict[str, Any]

class DcatSchema(DataCite45Schema):
    _files: Method

    def get_files(self, obj: _JSON) -> _Missing: ...
    def get_subjects(self, obj: _JSON) -> list[dict[str, str | None]] | _Missing: ...
