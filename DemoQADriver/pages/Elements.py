# -*- coding: utf-8 -*-
from DemoQADriver.locators import ELEMENTS_MENU, MAIN_MENU
from DemoQADriver.pages.base_page import BasePage


class Elements(BasePage):
    """Elements section, opened from the DemoQA home page."""

    NAV_LOCATOR = MAIN_MENU['elements']
    READY_LOCATOR = ELEMENTS_MENU['text_box']
