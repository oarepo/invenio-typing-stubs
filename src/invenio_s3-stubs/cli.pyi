# Written by rpte-stubs. Put changes into stubs.toml, not here. b952f11449b50b8d
import click
from flask.cli import with_appcontext

@click.group()
def s3() -> None: ...
@s3.command("create-bucket")
@click.argument("bucket")
@with_appcontext
def create_bucket(bucket: str) -> None: ...
