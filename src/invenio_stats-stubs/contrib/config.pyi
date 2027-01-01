# Written by rpte-stubs. Put changes into stubs.toml, not here. b169dacf1ade36e9
from typing import Any

from invenio_stats.aggregations import StatAggregator as StatAggregator
from invenio_stats.contrib.event_builders import (
    build_file_unique_id as build_file_unique_id,
    build_record_unique_id as build_record_unique_id,
)
from invenio_stats.processors import (
    EventsIndexer as EventsIndexer,
    anonymize_user as anonymize_user,
    flag_robots as flag_robots,
)
from invenio_stats.queries import DateHistogramQuery as DateHistogramQuery, TermsQuery as TermsQuery

EVENTS_CONFIG: dict[str, dict[str, Any]]
AGGREGATIONS_CONFIG: dict[str, dict[str, Any]]
QUERIES_CONFIG: dict[str, dict[str, Any]]
