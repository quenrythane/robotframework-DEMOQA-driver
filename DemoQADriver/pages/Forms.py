# -*- coding: utf-8 -*-
from DemoQADriver.locators import FORMS_MENU, MAIN_MENU
from DemoQADriver.pages.base_page import BasePage


class Forms(BasePage):
    """Forms section, opened from the DemoQA home page."""

    NAV_LOCATOR = MAIN_MENU['forms']
    READY_LOCATOR = FORMS_MENU['practice_form']
