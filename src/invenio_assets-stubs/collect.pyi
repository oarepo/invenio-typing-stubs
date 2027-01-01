# Written by rpte-stubs. Put changes into stubs.toml, not here. 78f938ffba87f297
from flask.app import Flask
from flask.blueprints import Blueprint

def collect_staticroot_removal(app: Flask, blueprints: list[Flask | Blueprint]) -> list[Blueprint]: ...
