# -*- coding: utf-8 -*-
"""Base classes of all DemoQA page objects.

    BasePage            navigation + shared helpers
    ├── FormPage        "Choose Parameters": fill inputs and submit
    └── ResultPage      "Read All Parameters", "Read And Verify All Parameters"

A concrete page inherits what it needs, e.g. ``TextBox(FormPage, ResultPage)``,
and only declares its locators and the parts that really differ.
"""
from robot.api.deco import keyword

from DemoQADriver import session
from DemoQADriver.session import screenshot_on_failure


def normalize(name):
    """'Full Name' -> 'full_name', so tests can use human-readable names."""
    return name.strip().lower().replace(' ', '_')


class BasePage:
    ROBOT_LIBRARY_SCOPE = 'GLOBAL'
    ROBOT_LIBRARY_DOC_FORMAT = 'ROBOT'
    # Only methods decorated with @keyword become keywords. Helpers stay hidden
    # even if someone forgets the leading underscore.
    ROBOT_AUTO_KEYWORDS = False

    #: Link that opens this page from the menu of its parent page.
    NAV_LOCATOR = None
    #: Element whose visibility proves the page has rendered. Without it,
    #: keywords that count elements could run before the page is ready.
    READY_LOCATOR = None

    @property
    def _engine(self):
        return session.get_engine()

    @keyword('Navigate To Page')
    @screenshot_on_failure
    def navigate_to_page(self):
        """Open this page by clicking its link in the menu of the parent page."""
        self._engine.click(self.NAV_LOCATOR)
        if self.READY_LOCATOR:
            self._engine.wait_until_visible(self.READY_LOCATOR)

    @staticmethod
    def _pairs(params_and_values):
        if not params_and_values or len(params_and_values) % 2:
            raise ValueError(
                f'Expected pairs: name, value, name, value, ... Got: {list(params_and_values)}')
        return list(zip(params_and_values[::2], params_and_values[1::2]))

    @staticmethod
    def _lookup(locators, name):
        key = normalize(name)
        if key not in locators:
            raise ValueError(f"Unsupported parameter '{name}'. Supported: {', '.join(locators)}.")
        return locators[key]

    @staticmethod
    def _verify(actual, expected):
        if not expected:
            raise ValueError('Give at least one name=value pair to verify.')
        for name, value in expected.items():
            key = normalize(name)
            if key not in actual:
                raise AssertionError(f"No '{name}' in the result. Available: {', '.join(actual)}.")
            if actual[key] != value:
                raise AssertionError(f"'{name}': expected {value!r}, got {actual[key]!r}.")
        return actual


class FormPage(BasePage):
    #: Parameter name -> input locator.
    INPUTS = {}
    SUBMIT = None

    @keyword('Choose Parameters')
    @screenshot_on_failure
    def choose_parameters(self, *params_and_values):
        """Fill the form and submit it.

        | Choose Parameters | Full Name | Jan Kowalski | Email | jan@example.com |
        """
        fields = self._fields(params_and_values)
        self._before_fill()
        self._fill_and_submit(fields)

    def _fields(self, params_and_values):
        # Resolve all names before typing anything: a typo in the last
        # parameter fails the keyword before the form is half filled.
        return [(self._lookup(self.INPUTS, name), value)
                for name, value in self._pairs(params_and_values)]

    def _before_fill(self):
        """Hook: override when the form has to be opened first."""

    def _fill_and_submit(self, fields):
        for locator, value in fields:
            self._engine.fill(locator, value)
        self._engine.click(self.SUBMIT)


class ResultPage(BasePage):

    @keyword('Read All Parameters')
    @screenshot_on_failure
    def read_all_parameters(self):
        """Return the result shown on the page as a dictionary."""
        return self._read()

    @keyword('Read And Verify All Parameters')
    @screenshot_on_failure
    def read_and_verify_all_parameters(self, **expected):
        """Fail if any given value differs from the result shown on the page.

        | Read And Verify All Parameters | full_name=Jan Kowalski | email=jan@example.com |
        """
        return self._verify(self._read(), expected)

    def _read(self):
        raise NotImplementedError(f'{type(self).__name__} must implement _read().')
