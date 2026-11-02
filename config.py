"""Application configuration objects.

Every environment (development, testing, production) inherits from ``Config``
and only overrides what it needs.  Environment variables are used for the
sensitive or machine specific values so that nothing is hard-coded.
"""

from __future__ import annotations

import os


BASE_DIR = os.path.abspath(os.path.dirname(__file__))
INSTANCE_DIR = os.path.join(BASE_DIR, "instance")


class Config:
    """Base configuration shared by all environments."""

    SECRET_KEY = os.environ.get("SECRET_KEY", "change-me-in-production")
    DATABASE = os.environ.get("DATABASE_PATH", os.path.join(INSTANCE_DIR, "sms.sqlite3"))
    JSON_SORT_KEYS = False
    APP_NAME = "Student Management System"
    APP_VERSION = "1.0.0"
    UNIVERSITY = "Mohamed Khider University - Biskra"
    MODULE = "Agile Management Methods"


class DevelopmentConfig(Config):
    DEBUG = True
    TEMPLATES_AUTO_RELOAD = True


class TestingConfig(Config):
    TESTING = True
    DEBUG = False
    DATABASE = os.environ.get("TEST_DATABASE_PATH", os.path.join(INSTANCE_DIR, "test.sqlite3"))


class ProductionConfig(Config):
    DEBUG = False
    SESSION_COOKIE_HTTPONLY = True
    SESSION_COOKIE_SAMESITE = "Lax"


CONFIGS = {
    "development": DevelopmentConfig,
    "testing": TestingConfig,
    "production": ProductionConfig,
    "default": DevelopmentConfig,
}


def get_config(name: str | None = None) -> type[Config]:
    """Return the configuration class matching ``name`` (or ``$FLASK_ENV``)."""
    key = (name or os.environ.get("FLASK_ENV") or "default").lower()
    return CONFIGS.get(key, CONFIGS["default"])
