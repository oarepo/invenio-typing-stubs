# Written by rpte-stubs. Put changes into stubs.toml, not here. f1b3576d6fa07ef5
import click
from _typeshed import Incomplete
from flask.cli import with_appcontext

@click.group()
def s3() -> Incomplete: ...
@s3.command("create-bucket")
@click.argument("bucket")
@with_appcontext
def create_bucket(bucket: Incomplete) -> None: ...
