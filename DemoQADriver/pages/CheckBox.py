# -*- coding: utf-8 -*-
from robot.api.deco import keyword

from DemoQADriver.locators import CHECK_BOX, ELEMENTS_MENU
from DemoQADriver.pages.base_page import ResultPage
from DemoQADriver.session import screenshot_on_failure

# Safety limit: the tree has 6 expandable nodes, so 50 means something is wrong.
_MAX_EXPAND_CLICKS = 50


class CheckBox(ResultPage):
    """Elements > Check Box: a tree of checkboxes."""

    NAV_LOCATOR = ELEMENTS_MENU['check_box']
    READY_LOCATOR = CHECK_BOX['READY']

    @keyword('Choose Parameters')
    @screenshot_on_failure
    def choose_parameters(self, *node_names):
        """Tick tree nodes by their titles, exactly as shown on the page.

        | Choose Parameters | Notes | Angular |
        """
        if not node_names:
            raise ValueError('Give at least one node title, e.g. Notes.')
        self._expand_all()
        for name in node_names:
            locator = CHECK_BOX['NODE_CHECKBOX'].format(name)
            if not self._engine.count(locator):
                raise ValueError(f"No node titled '{name}' in the tree.")
            self._engine.click(locator)

    def _expand_all(self):
        for _ in range(_MAX_EXPAND_CLICKS):
            if not self._engine.count(CHECK_BOX['COLLAPSED_NODES']):
                return
            self._engine.click(CHECK_BOX['FIRST_COLLAPSED_NODE'])
        raise RuntimeError(f'Tree still not expanded after {_MAX_EXPAND_CLICKS} clicks.')

    def _read(self):
        return {'selected': self._engine.get_texts(CHECK_BOX['SELECTED_ITEMS'])}
