# -*- coding: utf-8 -*-
from robot.api.deco import keyword

from DemoQADriver.locators import ELEMENTS_MENU, WEB_TABLES
from DemoQADriver.pages.base_page import FormPage, normalize
from DemoQADriver.session import screenshot_on_failure


class WebTables(FormPage):
    """Elements > Web Tables: add, read, edit and delete table rows.

    ``row_index`` is the 0-based position of the row as currently shown.
    """

    NAV_LOCATOR = ELEMENTS_MENU['web_tables']
    READY_LOCATOR = WEB_TABLES['READY']
    INPUTS = WEB_TABLES['INPUTS']
    SUBMIT = WEB_TABLES['SUBMIT']

    def _before_fill(self):
        # "Choose Parameters" adds a new record: open the empty form first.
        self._engine.click(WEB_TABLES['ADD'])

    @keyword('Read All Parameters')
    @screenshot_on_failure
    def read_all_parameters(self):
        """Return all rows as a list of dictionaries, e.g. ``${rows}[0][first_name]``."""
        return self._read_rows()

    @keyword('Read And Verify Row')
    @screenshot_on_failure
    def read_and_verify_row(self, row_index: int, **expected):
        """Fail if any given value differs from the row at ``row_index``.

        | Read And Verify Row | 0 | first_name=Cierra | age=39 |
        """
        return self._verify(self._row(row_index), expected)

    @keyword('Update Parameters')
    @screenshot_on_failure
    def update_parameters(self, row_index: int, *params_and_values):
        """Edit the row at ``row_index``.

        | Update Parameters | 0 | Salary | 15000 |
        """
        fields = self._fields(params_and_values)
        self._check_row_exists(row_index)
        self._engine.click(WEB_TABLES['ROW_EDIT'].format(row_index + 1))
        self._fill_and_submit(fields)

    @keyword('Delete')
    @screenshot_on_failure
    def delete(self, row_index: int):
        """Delete the row at ``row_index``."""
        self._check_row_exists(row_index)
        self._engine.click(WEB_TABLES['ROW_DELETE'].format(row_index + 1))

    def _check_row_exists(self, row_index):
        total = self._engine.count(WEB_TABLES['ROWS'])
        if not 0 <= row_index < total:
            raise AssertionError(f'No row {row_index}: the table has {total} rows.')

    def _row(self, row_index):
        self._check_row_exists(row_index)
        return self._read_rows()[row_index]

    def _read_rows(self):
        headers = [normalize(header) for header in self._engine.get_texts(WEB_TABLES['HEADERS'])]
        rows = []
        for position in range(1, self._engine.count(WEB_TABLES['ROWS']) + 1):
            cells = self._engine.get_texts(WEB_TABLES['ROW_CELLS'].format(position))
            rows.append({header: cell for header, cell in zip(headers, cells) if header != 'action'})
        return rows
