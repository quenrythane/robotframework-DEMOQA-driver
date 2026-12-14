# -*- coding: utf-8 -*-
from Browser import Browser, ElementState, SupportedBrowsers

from .base import Engine


class PlaywrightEngine(Engine):
    """Adapter for the Browser library (robotframework-browser, Playwright).

    Playwright waits for elements and scrolls them into view by itself, so the
    methods here are thinner than in the Selenium adapter.
    """

    def __init__(self, timeout='10s'):
        self._lib = Browser(timeout=timeout)

    @staticmethod
    def _xpath(locator):
        # Explicit prefix: Playwright auto-detects only selectors starting
        # with "//", not e.g. "(//tr)[1]".
        return f'xpath={locator}'

    def open(self, headless=False):
        self._lib.new_browser(SupportedBrowsers.chromium, headless=headless)
        self._lib.new_context(viewport={'width': 1920, 'height': 1080})
        self._lib.new_page()

    def close(self):
        self._lib.close_browser()

    def go_to(self, url):
        self._lib.go_to(url)

    def click(self, locator):
        self._lib.click(self._xpath(locator))

    def fill(self, locator, text):
        self._lib.fill_text(self._xpath(locator), text)

    def get_texts(self, locator):
        return [self._lib.get_text(element) for element in self._lib.get_elements(self._xpath(locator))]

    def count(self, locator):
        return self._lib.get_element_count(self._xpath(locator))

    def wait_until_visible(self, locator):
        self._lib.wait_for_elements_state(self._xpath(locator), ElementState.visible)

    def screenshot(self):
        self._lib.take_screenshot()
