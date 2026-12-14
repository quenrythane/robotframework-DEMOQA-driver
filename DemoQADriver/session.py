# -*- coding: utf-8 -*-
"""The engine shared by all DemoQADriver libraries.

Robot Framework creates every library (DemoQADriver, TextBox, CheckBox, ...)
as a separate object. They all have to click in the same browser, so the
engine opened by ``Open Browser`` is kept here, in one place.
"""
import functools

from robot.api import logger

_engine = None


def start(engine):
    global _engine
    _engine = engine


def stop():
    global _engine
    _engine = None


def get_engine():
    if _engine is None:
        raise RuntimeError("Browser is not open. Call 'DemoQADriver.Open Browser' first.")
    return _engine


def screenshot_on_failure(func):
    """Take a screenshot when the keyword fails, then re-raise the error.

    ``functools.wraps`` copies the attributes of the wrapped function. Without
    it the name set by ``@keyword("...")`` was lost and Robot Framework silently
    used the method name instead (the bug in the original packages).
    """
    @functools.wraps(func)
    def wrapper(*args, **kwargs):
        try:
            return func(*args, **kwargs)
        except Exception:
            if _engine is not None:
                try:
                    _engine.screenshot()
                except Exception as screenshot_error:
                    # A failed screenshot must not hide the original error.
                    logger.warn(f'Could not take a screenshot: {screenshot_error}')
            raise
    return wrapper
