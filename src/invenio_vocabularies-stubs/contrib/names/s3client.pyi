# Written by rpte-stubs. Put changes into stubs.toml, not here. fc1e99c700910225
from s3fs.core import S3FileSystem

class S3Client:
    fs: S3FileSystem

    def __init__(self, access_key: str, secret_key: str) -> None: ...
    def read_file(self, s3_path: str) -> bytes: ...

class S3OrcidClient(S3Client):
    def __init__(self) -> None: ...
