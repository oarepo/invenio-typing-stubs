# Written by rpte-stubs. Put changes into stubs.toml, not here. 5863d3012cf13904
from re import Pattern

from _typeshed import Incomplete

doi_regexp: Pattern
raid_regexp: Pattern
handle_regexp: Pattern
arxiv_post_2007_regexp: Pattern
arxiv_pre_2007_regexp: Pattern
arxiv_post_2007_with_class_regexp: Pattern
hal_regexp: Pattern
ads_regexp: Pattern
pmcid_regexp: Pattern
pmid_regexp: Pattern
ark_suffix_regexp: Pattern
lsid_regexp: Pattern
orcid_urls: list[str]
orcid_isni_ranges: list[tuple[int, int]]
gnd_regexp: Pattern
urn_resolver_url: str
sra_regexp: Pattern
bioproject_regexp: Pattern
biosample_regexp: Pattern
ENSEMBL_PREFIXES: tuple[str, ...]
ensembl_regexp: Pattern
uniprot_regexp: Pattern
refseq_regexp: Pattern
genome_regexp: Pattern
geo_regexp: Pattern
ARRAYEXPRESS_CODES: tuple[str, ...]
arrayexpress_array_regexp: Pattern
arrayexpress_experiment_regexp: Pattern
ascl_regexp: Pattern

def _create_rfc3987_reg_exps() -> dict[str, Pattern]: ...

rfc3987_reg_exps: dict[str, Pattern]
swh_before_qualifiers_regexp: Pattern
swh_qualifier_values_regexp: Pattern
ror_regexp: Pattern
viaf_urls: list[str]
viaf_regexp: Pattern
qid_regexp: Pattern
openalex_regexp: Pattern

def _convert_x_to_10(x: str) -> int: ...

is_isbn10: Incomplete
is_isbn13: Incomplete
email_regexp: Pattern
sha1_regexp: Pattern
cstr_regexp: Pattern
RRID_CODES: tuple[str, ...]
rrid_regexp: Pattern
isni_urls: tuple[str, str]
