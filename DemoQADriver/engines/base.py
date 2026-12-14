# -*- coding: utf-8 -*-
"""Contract that every browser engine adapter must fulfil.

Page objects talk only to this interface, never to SeleniumLibrary or Browser
directly. Thanks to ``ABC`` an adapter that forgets a method cannot even be
instantiated, so a half-working engine fails immediately instead of in the
middle of a test.

All locators passed to an engine are plain XPath expressions
(see ``DemoQADriver/locators.py``). Each adapter translates them to the syntax
of its own library.
"""
from abc import ABC, abstractmethod


class Engine(ABC):

    @abstractmethod
    def open(self, headless: bool) -> None:
        """Start a browser with a 1920x1080 viewport."""

    @abstractmethod
    def close(self) -> None:
        """Close the browser started by ``open``."""

    @abstractmethod
    def go_to(self, url: str) -> None:
        """Load ``url`` in the current page."""

    @abstractmethod
    def click(self, locator: str) -> None:
        """Wait until the element is visible, then click it."""

    @abstractmethod
    def fill(self, locator: str, text: str) -> None:
        """Clear the input and type ``text`` into it."""

    @abstractmethod
    def get_texts(self, locator: str) -> list:
        """Return visible texts of all matching elements (empty list if none)."""

    @abstractmethod
    def count(self, locator: str) -> int:
        """Return how many elements match, without waiting."""

    @abstractmethod
    def wait_until_visible(self, locator: str) -> None:
        """Wait until a single element is visible, fail after the engine timeout."""

    @abstractmethod
    def screenshot(self) -> None:
        """Save a screenshot and embed it in the Robot Framework log."""
