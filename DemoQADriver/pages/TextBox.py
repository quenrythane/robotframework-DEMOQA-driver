# -*- coding: utf-8 -*-
from DemoQADriver.locators import ELEMENTS_MENU, TEXT_BOX
from DemoQADriver.pages.base_page import FormPage, ResultPage, normalize


class TextBox(FormPage, ResultPage):
    """Elements > Text Box: a contact form that echoes the submitted data."""

    NAV_LOCATOR = ELEMENTS_MENU['text_box']
    READY_LOCATOR = TEXT_BOX['INPUTS']['full_name']
    INPUTS = TEXT_BOX['INPUTS']
    SUBMIT = TEXT_BOX['SUBMIT']

    def _read(self):
        self._engine.wait_until_visible(TEXT_BOX['FIRST_OUTPUT_LINE'])
        result = {}
        for line in self._engine.get_texts(TEXT_BOX['OUTPUT_LINES']):
            # partition splits on the FIRST colon only, so a value such as
            # "ul. Długa: 5" stays whole (split(':') used to crash on it).
            label, _, value = line.partition(':')
            key = normalize(label)
            result[TEXT_BOX['OUTPUT_LABELS'].get(key, key)] = value.strip()
        return result
