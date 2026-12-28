# 🚀 EPAM Python E2E Automation Framework

<p align="center">
  **A unified automation framework for API, UI and Mobile testing.**

  Built with Python, designed for flexibility and reliable test execution.
</p>

<p align="center">
  <img src="https://img.shields.io/badge/Python-3.10-blue?logo=python&logoColor=white">
  <img src="https://img.shields.io/badge/Pytest-9.2-0A9EDC?logo=pytest&logoColor=white">
  <img src="https://img.shields.io/badge/Playwright-Supported-2EAD33?logo=playwright&logoColor=white">
  <img src="https://img.shields.io/badge/Selenium-Supported-43B02A?logo=selenium&logoColor=white">
  <img src="https://img.shields.io/badge/Allure-Reporting-FF6A00">
</p>

---

## ✨ Features

|     | Feature                | Description                                           |
| --- | ---------------------- | ----------------------------------------------------- |
| 🌐  | **Multi-Engine**       | Run the same UI tests with Playwright or Selenium.    |
| 🔌  | **API Testing**        | Reusable API clients and request handling.            |
| 🖥️ | **UI Testing**         | Page-based UI automation.                             |
| 📱  | **Mobile Testing**     | Dedicated mobile testing structure.                   |
| ⚡   | **Parallel Execution** | Execute tests concurrently with pytest-xdist.         |
| 📊  | **Allure Reporting**   | Detailed test reports and execution results.          |
| 📸  | **Failure Artifacts**  | Automatic screenshots, traces and stdout attachments. |
| 🐳  | **Selenium Grid**      | Remote browser execution with Docker Compose.         |

## 🛠️ Installation

Clone the repository and install the dependencies:

```bash
git clone https://github.com/slymanAktas/epam-with-pytest-e2e.git
cd epam-with-pytest-e2e

# Create virtual environment
python -m venv .venv

# Activate environment (macOS/Linux)
source .venv/bin/activate

# Install dependencies
pip install -r requirements.txt

# Install Playwright browsers
python -m playwright install
```

## ▶️ Running Tests

**🚀 One Test Suite. Two Automation Engines. Zero Code Changes.**

Run your entire UI test suite with either Selenium or Playwright by simply changing a single command-line parameter — no test code modifications required.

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

**Available Parameters**

| Parameter  | Description                               | Default      |
| ---------- | ----------------------------------------- | ------------ |
| `-n auto`  | Parallel execution                        | -            |
| `--env`    | Environment (`dev`, `test`)               | `test`       |
| `--engine` | Browser engine (`playwright`, `selenium`) | Config value |

## 📊 Allure Reports

Test results are automatically collected in `allure-results`.

**Open the report:**

```bash
allure serve allure-results
```

**Generate a standalone HTML report:**

```bash
allure generate allure-results --clean -o allure-report
```

<p align="center">
  <img src="docs/images/allure_example.png" width="100%" alt="Allure Report">
</p>

## 🔍 Failure Artifacts

When a UI test fails, the framework automatically attaches the following artifacts to the Allure report:

- 📸 Screenshot
- 🎬 Playwright Trace
- 📋 stdout

Playwright traces can be inspected using Trace Viewer:

```bash
playwright show-trace artifacts/traces/<trace-file>.zip
```

<p align="center">
  <img src="docs/images/playwright_trace_example.png" width="100%" alt="Playwright Trace Viewer">
</p>

## 🏗️ Architecture Overview

<img src="docs/images/epam_architecture.png" width="100%" alt="EPAM Framework Architecture">

## 📁 Project Structure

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
├── docs/
│   └── images/
├── enums/
├── exceptions/
├── tests/
│   ├── api/
│   ├── mobile/
│   └── ui/
├── utils/
├── visitors/
├── docker-compose.yml
├── pytest.ini
├── requirements.txt
└── README.md
```

## 🐳 Selenium Grid (Optional)

For remote browser execution, a Selenium Grid setup is available via [Docker Compose](docker-compose.yml).

**Start Selenium Grid with 10 Chrome and 10 Firefox nodes:**

```bash
docker compose up -d --scale chrome=10 --scale firefox=10
```

**Grid Console:**

[http://localhost:4444](http://localhost:4444)

**Stop Selenium Grid:**

```bash
docker compose down
```

Selenium Grid is optional and can be started whenever remote browser execution is needed.

---

<p align="center">
  **Built with Python ❤️**
</p>