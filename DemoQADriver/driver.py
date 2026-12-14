# -*- coding: utf-8 -*-
from robot.api.deco import keyword

from DemoQADriver import session
from DemoQADriver.engines import create_engine
from DemoQADriver.locators import CONSENT_BUTTON, HOME_URL
from DemoQADriver.session import screenshot_on_failure


class DemoQADriver:
    """Opens and closes the browser for all DemoQADriver page libraries.

    The engine is chosen once, when the library is imported:

    | Library | DemoQADriver | engine=selenium |
    | Library | DemoQADriver | engine=playwright |
    """

    ROBOT_LIBRARY_SCOPE = 'GLOBAL'
    ROBOT_LIBRARY_DOC_FORMAT = 'ROBOT'
    ROBOT_AUTO_KEYWORDS = False

    def __init__(self, engine='selenium'):
        self._engine = create_engine(engine)
        self._is_open = False

    @keyword('Open Browser')
    def open_browser(self, headless: bool = False):
        """Start the browser. All page libraries will use it."""
        self._engine.open(headless=headless)
        self._is_open = True
        session.start(self._engine)

    @keyword('Navigate To Page')
    @screenshot_on_failure
    def navigate_to_page(self, url=HOME_URL):
        """Go to ``url`` (the DemoQA home page by default) and accept cookies if asked."""
        self._engine.go_to(url)
        if self._engine.count(CONSENT_BUTTON):
            self._engine.click(CONSENT_BUTTON)

    @keyword('Close Browser')
    def close_browser(self):
        """Close the browser. Does nothing if it is not open, so it is safe in teardown."""
        session.stop()
        if self._is_open:
            self._is_open = False
            self._engine.close()
