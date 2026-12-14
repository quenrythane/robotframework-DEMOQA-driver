*** Settings ***
Resource         ../resources/demoqa.resource
Test Setup       Run Keywords    Open DemoQA Elements Page    AND    WebTables.Navigate To Page
Test Teardown    Close Browser


*** Test Cases ***
Added Record Appears As Last Row
    ${before}=    Get Row Count
    WebTables.Choose Parameters
    ...    First Name    Jan
    ...    Last Name     Kowalski
    ...    Email         jan@example.com
    ...    Age           30
    ...    Salary        5000
    ...    Department    QA
    ${after}=    Get Row Count
    Should Be Equal As Integers    ${after}    ${before + 1}
    WebTables.Read And Verify Row    ${before}
    ...    first_name=Jan    last_name=Kowalski    email=jan@example.com
    ...    age=30    salary=5000    department=QA

Edited Record Shows New Value
    ${first}=    Get Row    0
    WebTables.Update Parameters    0    Salary    15000
    WebTables.Read And Verify Row    0    first_name=${first}[first_name]    salary=15000

Deleted Record Disappears From Table
    ${before}=    Get Row Count
    ${second}=    Get Row    1
    WebTables.Delete    0
    ${after}=    Get Row Count
    Should Be Equal As Integers    ${after}    ${before - 1}
    WebTables.Read And Verify Row    0    email=${second}[email]

Row Index Means Current Position After Deletion
    [Documentation]    Regression: the old code used the record id (index + 1) instead of
    ...                the row position, so after a deletion it edited a wrong or missing row.
    ${second}=    Get Row    1
    WebTables.Delete    0
    WebTables.Update Parameters    0    Salary    1
    WebTables.Read And Verify Row    0    email=${second}[email]    salary=1


*** Keywords ***
Get Row Count
    ${rows}=    WebTables.Read All Parameters
    ${count}=    Get Length    ${rows}
    RETURN    ${count}

Get Row
    [Arguments]    ${index}
    ${rows}=    WebTables.Read All Parameters
    RETURN    ${rows}[${index}]
