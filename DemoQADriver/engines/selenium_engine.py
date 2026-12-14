# -*- coding: utf-8 -*-
from selenium import webdriver
from SeleniumLibrary import SeleniumLibrary

from .base import Engine


class SeleniumEngine(Engine):
    """Adapter for SeleniumLibrary.

    Selenium does not wait for elements on its own, so every action waits
    explicitly for visibility. This replaces the old ``Set Selenium Speed 0.2``,
    which slowed down every step instead of waiting for a concrete condition.
    """

    def __init__(self, timeout='10s'):
        self._lib = SeleniumLibrary(timeout=timeout)

    @staticmethod
    def _xpath(locator):
        return f'xpath:{locator}'

    def open(self, headless=False):
        options = webdriver.ChromeOptions()
        options.add_experimental_option('excludeSwitches', ['enable-automation'])
        if headless:
            options.add_argument('--headless=new')
        # Selenium Manager (built into Selenium 4.6+) downloads a matching
        # chromedriver, so chromedriver_autoinstaller is no longer needed.
        self._lib.create_webdriver('Chrome', options=options)
        self._lib.set_window_size(1920, 1080)

    def close(self):
        self._lib.close_browser()

    def go_to(self, url):
        self._lib.go_to(url)

    def click(self, locator):
        locator = self._xpath(locator)
        self._lib.wait_until_element_is_visible(locator)
        # DemoQA shows ads that can cover elements below the fold.
        self._lib.scroll_element_into_view(locator)
        self._lib.click_element(locator)

    def fill(self, locator, text):
        locator = self._xpath(locator)
        self._lib.wait_until_element_is_visible(locator)
        self._lib.input_text(locator, text, clear=True)

    def get_texts(self, locator):
        return [element.text for element in self._lib.get_webelements(self._xpath(locator))]

    def count(self, locator):
        return self._lib.get_element_count(self._xpath(locator))

    def wait_until_visible(self, locator):
        self._lib.wait_until_element_is_visible(self._xpath(locator))

    def screenshot(self):
        self._lib.capture_page_screenshot()
