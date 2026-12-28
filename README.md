# EPAM Python E2E Automation Framework

A Python-based test automation framework supporting API, UI and Mobile testing.

Supports both **Playwright and Selenium**, with parallel execution and Allure reporting.

## Installation

Clone the repository and install the dependencies:

```bash
git clone https://github.com/slymanAktas/epam-with-pytest-e2e.git
cd epam-with-pytest-e2e

# Create virtual environment
python -m venv .venv

# Activate virtual environment (macOS/Linux)
source .venv/bin/activate

# Install dependencies
pip install -r requirements.txt

# Install Playwright browsers
python -m playwright install
```

## Running Tests

Run all tests using pytest:

```bash
# Default configuration
pytest -n auto

# Select environment
pytest -n auto --env=dev

# Run with Playwright
pytest -n auto --engine=playwright

# Run with Selenium
pytest -n auto --engine=selenium

# Combine environment and engine
pytest -n auto --env=dev --engine=selenium
```

| Parameter | Description | Default |
|---|---|---|
| `-n auto` | Parallel execution | - |
| `--env` | Environment (`dev`, `test`) | `test` |
| `--engine` | Browser engine (`playwright`, `selenium`) | Config value |

The same test suite can run with either Playwright or Selenium by simply changing the engine parameter.

## Allure Reports

Test results are automatically collected in `allure-results`.

**Open the report:**

```bash
allure serve allure-results
```

**Generate a standalone HTML report:**

```bash
allure generate allure-results --clean -o allure-report
```

<img src="docs/images/allure_example.png" width="600" alt="Allure Report">

## Failure Artifacts

When a UI test fails, the framework automatically attaches the following artifacts to the Allure report:

- Screenshot
- Playwright Trace
- stdout

Playwright traces can be inspected using Trace Viewer:

```bash
playwright show-trace artifacts/traces/<trace-file>.zip
```

<img src="docs/images/playwright_trace_example.png" width="600" alt="Playwright Trace Viewer">

## Project Structure

```text
├── artifacts/
│   ├── screenshots/
│   └── traces/
├── clients/
│   ├── api_clients/
│   └── browsers/
├── components/
│   ├── pages/
│   └── services/
├── config/
│   └── properties/
├── context/
├── enums/
├── exceptions/
├── tests/
│   ├── api/
│   ├── mobile/
│   └── ui/
├── utils/
├── visitors/
├── pytest.ini
├── requirements.txt
└── README.md
```