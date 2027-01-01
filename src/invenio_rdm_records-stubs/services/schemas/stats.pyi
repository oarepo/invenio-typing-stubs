# Written by rpte-stubs. Put changes into stubs.toml, not here. eab9c01128fb6828
from marshmallow import Schema
from marshmallow.fields import Float, Integer, Nested

class PartialStatsSchema(Schema):
    views: Integer
    unique_views: Integer
    downloads: Integer
    unique_downloads: Integer
    data_volume: Float

class StatsSchema(Schema):
    this_version: Nested
    all_versions: Nested
