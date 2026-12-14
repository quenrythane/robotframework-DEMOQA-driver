*** Settings ***
Resource         ../resources/demoqa.resource
Test Setup       Run Keywords    Open DemoQA Elements Page    AND    CheckBox.Navigate To Page
Test Teardown    Close Browser


*** Test Cases ***
Selecting Leaf Node Selects Only That Node
    CheckBox.Choose Parameters    Notes
    ${expected}=    Create List    notes
    CheckBox.Read And Verify All Parameters    selected=${expected}

Selecting Parent Node Selects All Its Children
    CheckBox.Choose Parameters    Desktop
    ${expected}=    Create List    desktop    notes    commands
    CheckBox.Read And Verify All Parameters    selected=${expected}
