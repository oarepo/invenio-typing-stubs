# Written by rpte-stubs. Put changes into stubs.toml, not here. 55bbaadae217212b
from flask.app import Flask
from flask.blueprints import Blueprint
from flask.sansio.scaffold import Scaffold

def collect_staticroot_removal(app: Flask, blueprints: list[Scaffold]) -> list[Blueprint]: ...
