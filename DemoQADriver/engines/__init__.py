# -*- coding: utf-8 -*-
from .base import Engine

ENGINES = ('selenium', 'playwright')


def create_engine(name):
    """Return an adapter for the engine called ``name``.

    Imports are lazy: someone who uses only Selenium does not need
    robotframework-browser (and Node.js) installed, and vice versa.
    """
    name = name.strip().lower()
    if name == 'selenium':
        from .selenium_engine import SeleniumEngine
        return SeleniumEngine()
    if name == 'playwright':
        from .playwright_engine import PlaywrightEngine
        return PlaywrightEngine()
    raise ValueError(f"Unknown engine '{name}'. Available engines: {', '.join(ENGINES)}.")


__all__ = ['Engine', 'ENGINES', 'create_engine']
