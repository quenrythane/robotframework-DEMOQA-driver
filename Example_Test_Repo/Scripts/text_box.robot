*** Settings ***
Resource         ../resources/demoqa.resource
Test Setup       Run Keywords    Open DemoQA Elements Page    AND    TextBox.Navigate To Page
Test Teardown    Close Browser


*** Test Cases ***
Submitted Form Shows Entered Contact Data
    TextBox.Choose Parameters
    ...    Full Name          Jan Kowalski
    ...    Email              jan@example.com
    ...    Permanent Address  Kraków
    TextBox.Read And Verify All Parameters
    ...    full_name=Jan Kowalski
    ...    email=jan@example.com
    ...    permanent_address=Kraków

Address Containing Colon Is Shown Unchanged
    [Documentation]    Regression: the old parser split every output line on each colon.
    TextBox.Choose Parameters    Current Address    ul. Długa: 5
    TextBox.Read And Verify All Parameters    current_address=ul. Długa: 5
