# -*- coding: utf-8 -*-
"""All DemoQA locators (XPath). When the HTML of the page changes, fix it here.

Keys of INPUTS dictionaries are the parameter names used in keywords:
"Full Name" in a test becomes ``full_name`` here.
"""

HOME_URL = 'https://demoqa.com/'
CONSENT_BUTTON = "//p[contains(text(), 'Consent')]"

MAIN_MENU = {
    'elements': '//*[@href="/elements"]',
    'forms': '//*[@href="/forms"]',
    'alerts_frame_windows': '//*[@href="/alertsWindows"]',
    'widgets': '//*[@href="/widgets"]',
    'interactions': '//*[@href="/interaction"]',
    'book_store_application': '//*[@href="/books"]',
}

ELEMENTS_MENU = {
    'text_box': '//*[@href="/text-box"]',
    'check_box': '//*[@href="/checkbox"]',
    'radio_button': '//*[@href="/radio-button"]',
    'web_tables': '//*[@href="/webtables"]',
    'buttons': '//*[@href="/buttons"]',
    'links': '//*[@href="/links"]',
}

FORMS_MENU = {
    'practice_form': '//*[@href="/automation-practice-form"]',
}

TEXT_BOX = {
    'INPUTS': {
        'full_name': '//*[@id="userName"]',
        'email': '//*[@id="userEmail"]',
        'current_address': '//*[@id="currentAddress"]',
        'permanent_address': '//*[@id="permanentAddress"]',
    },
    'SUBMIT': '//*[@id="submit"]',
    'OUTPUT_LINES': '//*[@id="output"]//p',
    'FIRST_OUTPUT_LINE': '(//*[@id="output"]//p)[1]',
    # Label shown in the output -> input name, so that tests use the same
    # names for filling and verifying. "Permananet" is a typo on the page.
    'OUTPUT_LABELS': {
        'name': 'full_name',
        'email': 'email',
        'current_address': 'current_address',
        'permananet_address': 'permanent_address',
    },
}

CHECK_BOX = {
    'READY': '(//span[@role="checkbox"])[1]',
    'COLLAPSED_NODES': '//span[contains(@class, "rc-tree-switcher_close")]',
    'FIRST_COLLAPSED_NODE': '(//span[contains(@class, "rc-tree-switcher_close")])[1]',
    # {} is replaced with the node title, e.g. "Notes".
    'NODE_CHECKBOX': '//span[@role="checkbox" and @aria-label="Select {}"]',
    'SELECTED_ITEMS': '//*[@id="result"]/span[contains(@class, "text-success")]',
}

WEB_TABLES = {
    'INPUTS': {
        'first_name': '//*[@id="firstName"]',
        'last_name': '//*[@id="lastName"]',
        'email': '//*[@id="userEmail"]',
        'age': '//*[@id="age"]',
        'salary': '//*[@id="salary"]',
        'department': '//*[@id="department"]',
    },
    'ADD': '//*[@id="addNewRecordButton"]',
    'SUBMIT': '//*[@id="submit"]',
    'READY': '(//table/thead//th)[1]',
    'HEADERS': '//table/thead//th',
    'ROWS': '//table/tbody/tr',
    # {} is the 1-based row position. Position, not record id: ids do not
    # shift after a row is deleted, positions do.
    'ROW_CELLS': '(//table/tbody/tr)[{}]/td',
    'ROW_EDIT': '(//table/tbody/tr)[{}]//span[@title="Edit"]',
    'ROW_DELETE': '(//table/tbody/tr)[{}]//span[@title="Delete"]',
}
