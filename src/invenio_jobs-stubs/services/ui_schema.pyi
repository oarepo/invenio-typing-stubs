# Written by rpte-stubs. Put changes into stubs.toml, not here. 51eabc9a977882f7
from marshmallow import Schema
from marshmallow.fields import Integer, Nested, String
from marshmallow_oneofschema import OneOfSchema

class IntervalScheduleUISchema(Schema):
    microseconds: Integer
    milliseconds: Integer
    seconds: Integer
    minutes: Integer
    hours: Integer
    days: Integer
    weeks: Integer

class CrontabScheduleUISchema(Schema):
    minute: String
    hour: String
    day_of_week: String
    day_of_month: String
    month_of_year: String

class ScheduleUISchema(OneOfSchema):
    interval: Nested
    crontab: Nested
