# Python UI + API Automation Framework

This project is a demo automation framework for interview practice and local
extension. It keeps UI automation and API automation in one repository while
separating their test runners and test code.

## Tech Stack

- UI: Python + Selenium + behave
- API: Python + requests + pytest
- Data: YAML
- Database: SQLAlchemy + PyMySQL
- Report: Allure
- Browser: Chrome

## Project Structure

```text
automation_framework/
  api/                 # API clients and pytest cases
  common/              # Shared config, YAML, logging, assertions, DB client
  config/              # Environment and database config
  data/                # YAML test data
  logs/                # Runtime logs
  reports/             # Allure results
  ui/                  # Selenium + behave UI tests
```

## Prerequisites

Install Python 3.11+ and make sure `python` and `pip` are available in your
terminal.

Allure CLI is also required if you want to open the generated report:

```bash
allure --version
```

## Install

```bash
cd automation_framework
python -m venv .venv
.venv\Scripts\activate
pip install -r requirements.txt
```

## Run API Tests

```bash
pytest api/testcases --alluredir=reports/allure-results
```

## Run UI Tests

```bash
behave ui/features -f allure_behave.formatter:AllureFormatter -o reports/allure-results
```

## Open Allure Report

```bash
allure serve reports/allure-results
```

## Database Usage

Edit `config/db.yaml` before running database tests.

Database tests are skipped by default. Enable them explicitly:

```bash
$env:RUN_DB_TESTS="true"
pytest api/testcases/test_database.py -m db --alluredir=reports/allure-results
```

Example code:

```python
from common.db_client import DBClient

db = DBClient.from_config()
row = db.query_one("SELECT * FROM users WHERE id = :id", {"id": 1})
db.close()
```

## Environment Selection

The default environment is defined in `config/config.yaml`:

```yaml
env: test
```

Override it at runtime:

```bash
$env:TEST_ENV="dev"
pytest api/testcases
```

## Interview Talking Points

- UI and API tests share config, logging, YAML loading, assertions, and DB access.
- UI uses BDD features for business readability.
- API tests use pytest because it is fast, flexible, and CI-friendly.
- Database tests are marked separately so normal regression does not depend on
  an external MySQL instance.
- Allure provides one report for both UI and API execution results.
