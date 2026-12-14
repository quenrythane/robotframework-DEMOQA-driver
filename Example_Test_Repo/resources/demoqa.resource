*** Settings ***
Documentation    Shared setup for all example suites.
...              The engine is chosen from the command line, the tests stay the same:
...              robot --pythonpath . -v ENGINE:playwright Example_Test_Repo
Library          DemoQADriver    engine=${ENGINE}
Library          DemoQADriver.pages.Elements     AS    Elements
Library          DemoQADriver.pages.TextBox      AS    TextBox
Library          DemoQADriver.pages.CheckBox     AS    CheckBox
Library          DemoQADriver.pages.WebTables    AS    WebTables


*** Variables ***
${ENGINE}        selenium
${HEADLESS}      ${False}


*** Keywords ***
Open DemoQA Elements Page
    Open Browser    headless=${HEADLESS}
    DemoQADriver.Navigate To Page
    Elements.Navigate To Page
