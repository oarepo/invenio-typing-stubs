# Written by rpte-stubs. Put changes into stubs.toml, not here. 79033a34e3014fe7
from typing import Any

from invenio_vocabularies.contrib.affiliations.datastreams import (
    AffiliationsRORTransformer,
    AffiliationsServiceWriter,
    EDMOOrganizationTransformer,
    OpenAIREOrganizationTransformer,
)
from invenio_vocabularies.contrib.awards.datastreams import (
    AwardsServiceWriter,
    CORDISProjectHTTPReader,
    CORDISProjectTransformer,
    OpenAIREProjectTransformer,
)
from invenio_vocabularies.contrib.common.openaire.datastreams import OpenAIREHTTPReader
from invenio_vocabularies.contrib.common.ror.datastreams import RORHTTPReader, RORTransformer
from invenio_vocabularies.contrib.funders.datastreams import FundersRORTransformer, FundersServiceWriter
from invenio_vocabularies.contrib.names.datastreams import NamesServiceWriter, OrcidDataSyncReader, OrcidTransformer
from invenio_vocabularies.contrib.subjects.datastreams import SubjectsServiceWriter
from invenio_vocabularies.contrib.subjects.euroscivoc.datastreams import EuroSciVocSubjectsTransformer
from invenio_vocabularies.contrib.subjects.gemet.datastreams import GEMETSubjectsTransformer
from invenio_vocabularies.contrib.subjects.mesh.datastreams import MeshSubjectsTransformer
from invenio_vocabularies.contrib.subjects.nvs.datastreams import NVSSubjectsTransformer
from invenio_vocabularies.datastreams.readers import (
    CSVReader,
    GzipReader,
    JsonLinesReader,
    JsonReader,
    OAIPMHReader,
    RDFReader,
    SimpleHTTPReader,
    SPARQLReader,
    TarReader,
    XMLReader,
    YamlReader,
    ZipReader,
)
from invenio_vocabularies.datastreams.transformers import XMLTransformer
from invenio_vocabularies.datastreams.writers import AsyncWriter, ServiceWriter, YamlWriter

from .datastreams import DataStream

class OptionsConfigMixin:
    CONFIG_VAR: str | None

    @classmethod
    def options(
        cls,
    ) -> dict[
        str,
        type[
            EDMOOrganizationTransformer
            | OpenAIREOrganizationTransformer
            | CORDISProjectHTTPReader
            | CORDISProjectTransformer
            | OpenAIREProjectTransformer
            | OpenAIREHTTPReader
            | RORHTTPReader
            | RORTransformer
            | OrcidDataSyncReader
            | OrcidTransformer
            | EuroSciVocSubjectsTransformer
            | GEMETSubjectsTransformer
            | MeshSubjectsTransformer
            | NVSSubjectsTransformer
            | CSVReader
            | GzipReader
            | JsonLinesReader
            | JsonReader
            | OAIPMHReader
            | RDFReader
            | SPARQLReader
            | SimpleHTTPReader
            | TarReader
            | XMLReader
            | YamlReader
            | ZipReader
            | XMLTransformer
            | AsyncWriter
            | ServiceWriter
            | YamlWriter
        ],
    ]: ...

class Factory:
    FACTORY_NAME: str | None

    @classmethod
    def create(
        cls, config: dict[str, Any]
    ) -> (
        AffiliationsRORTransformer
        | AffiliationsServiceWriter
        | EDMOOrganizationTransformer
        | AwardsServiceWriter
        | OpenAIREProjectTransformer
        | FundersRORTransformer
        | FundersServiceWriter
        | NamesServiceWriter
        | OrcidTransformer
        | SubjectsServiceWriter
        | EuroSciVocSubjectsTransformer
        | JsonLinesReader
        | JsonReader
        | RDFReader
        | SPARQLReader
        | SimpleHTTPReader
        | XMLReader
        | YamlReader
        | AsyncWriter
        | YamlWriter
    ): ...

class WriterFactory(Factory, OptionsConfigMixin):
    FACTORY_NAME: str
    CONFIG_VAR: str

class ReaderFactory(Factory, OptionsConfigMixin):
    FACTORY_NAME: str
    CONFIG_VAR: str

class TransformerFactory(Factory, OptionsConfigMixin):
    FACTORY_NAME: str
    CONFIG_VAR: str

class DataStreamFactory:
    @classmethod
    def create(
        cls,
        readers_config: list[dict[str, Any]],
        writers_config: list[dict[str, Any]],
        transformers_config: list[dict[str, str]] | None = None,
        **kwargs: Any,
    ) -> DataStream: ...
