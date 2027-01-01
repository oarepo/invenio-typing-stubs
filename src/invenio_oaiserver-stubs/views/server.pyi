# Written by rpte-stubs. Put changes into stubs.toml, not here. 133725acc9e1cb02
from collections.abc import Callable

from flask.blueprints import Blueprint as _Blueprint
from flask.wrappers import Response
from invenio_pidstore.errors import PIDDoesNotExistError as PIDDoesNotExistError
from invenio_rest.serializer import MarshmalDict
from itsdangerous import BadSignature
from itsdangerous.exc import BadSignature as _BadSignature
from marshmallow.exceptions import ValidationError
from webargs._types import ArgMap
from werkzeug.exceptions import UnprocessableEntity
from werkzeug.local import LocalProxy

from .. import response as xml
from ..errors import OAINoRecordsMatchError as OAINoRecordsMatchError
from ..verbs import make_request_validator as make_request_validator

use_args: Callable[[ArgMap[LocalProxy]], Callable[[Callable[[MarshmalDict], Response]], Callable[..., Response]]]
blueprint: _Blueprint

@blueprint.errorhandler(ValidationError)
@blueprint.errorhandler(422)
def validation_error(exception: UnprocessableEntity) -> tuple[bytes, int, dict[str, str]]: ...
@blueprint.errorhandler(PIDDoesNotExistError)
def pid_error(exception: PIDDoesNotExistError) -> tuple[bytes, int, dict[str, str]]: ...
@blueprint.errorhandler(BadSignature)
def resumptiontoken_error(exception: _BadSignature) -> tuple[bytes, int, dict[str, str]]: ...
@blueprint.errorhandler(OAINoRecordsMatchError)
def no_records_error(exception: OAINoRecordsMatchError) -> tuple[bytes, int, dict[str, str]]: ...
@blueprint.route("/oai2d", methods=["GET", "POST"])
def response(args: MarshmalDict) -> Response: ...
