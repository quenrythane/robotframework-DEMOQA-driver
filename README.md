# UI-via-CRUD-Driver

Biblioteka keywordów Robot Framework dla [DemoQA](https://demoqa.com/), zbudowana we wzorcu Page Object.
Każda strona ma jednolite API w stylu CRUD (`Choose Parameters`, `Read All Parameters`,
`Update Parameters`, `Delete`). Ten sam kod stron działa na **Selenium** i na **Playwright**.

## Architektura

```
Testy (.robot)                 Example_Test_Repo/
   │
Page Objects                   DemoQADriver/pages/
   │   BasePage                nawigacja, czekanie na READY_LOCATOR, helpery
   │   ├── FormPage            Choose Parameters (hook _before_fill)
   │   └── ResultPage          Read All Parameters, Read And Verify All Parameters
   │
Lokatory                       DemoQADriver/locators.py   (jedyne miejsce z XPathami)
   │
Kontrakt silnika               DemoQADriver/engines/base.py  (Engine, ABC)
   ├── SeleniumEngine          SeleniumLibrary
   └── PlaywrightEngine        Browser (robotframework-browser)
```

- **Dziedziczenie** usuwa duplikację między stronami: strona deklaruje swoje lokatory
  i nadpisuje tylko to, co naprawdę się różni.
- **Kompozycja (adapter)** usuwa duplikację między silnikami: strony wołają `Engine`,
  a nie konkretną bibliotekę. Nowy silnik = nowy adapter, bez zmian w stronach.

## Instalacja

```
python -m venv .venv
.venv\Scripts\pip install -r requirements.txt
.venv\Scripts\rfbrowser init chromium      # tylko dla Playwright, wymaga Node.js
```

## Uruchamianie testów

```
robot --pythonpath . Example_Test_Repo                                   # Selenium
robot --pythonpath . -v ENGINE:playwright Example_Test_Repo              # Playwright
robot --pythonpath . -v ENGINE:playwright -v HEADLESS:True Example_Test_Repo
```

## Użycie we własnych testach

```robotframework
*** Settings ***
Library    DemoQADriver    engine=selenium
Library    DemoQADriver.pages.Elements    AS    Elements
Library    DemoQADriver.pages.TextBox     AS    TextBox

*** Test Cases ***
Submitted Form Shows Entered Data
    Open Browser
    DemoQADriver.Navigate To Page
    Elements.Navigate To Page
    TextBox.Navigate To Page
    TextBox.Choose Parameters    Full Name    Jan Kowalski    Email    jan@example.com
    TextBox.Read And Verify All Parameters    full_name=Jan Kowalski    email=jan@example.com
    [Teardown]    Close Browser
```

Lista keywordów danej strony: `python -m robot.libdoc --pythonpath . DemoQADriver.pages.TextBox list`

## Zmiany względem wersji 1.x

- Jeden pakiet `DemoQADriver` zamiast `DemoQADriverPackageSelenium` i `DemoQADriverPackagePlaywright`.
  Silnik wybiera się argumentem `engine=`.
- Biblioteki importuje się jawnie w testach (`Library ... AS ...`), nie przez `import_library` w `__init__.py`.
- Naprawione: gubienie nazw keywordów przez dekorator, nieistniejące metody w wersji Playwright,
  parsowanie wartości z dwukropkiem, indeks wiersza po usunięciu rekordu, lokatory Check Box i Web Tables
  dopasowane do aktualnej strony, oczekiwanie na załadowanie strony zamiast `Set Selenium Speed`.
- Usunięte zależności: `chromedriver_autoinstaller` (zastępuje go Selenium Manager) i `lxml`.
