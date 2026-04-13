# Local Test Coverage Reporter

[![Python Version](https://img.shields.io/badge/Python-3.8+-blue.svg)](https://www.python.org/downloads/)
[![License](https://img.shields.io/badge/License-MIT-yellow.svg)](https://opensource.org/licenses/MIT)
[![GitHub Stars](https://img.shields.io/github/stars/local-test-coverage-reporter/local-test-coverage-reporter?style=flat-square&logo=github)](https://github.com/local-test-coverage-reporter/local-test-coverage-reporter)

**Local Test Coverage Reporter** is a lightweight, offline-first CLI tool designed to scan, run, and visualize code coverage reports locally. Engineered for developers and QA engineers, it orchestrates test discovery, instrumentation, and execution while enforcing configurable coverage thresholds to ensure code quality without relying on external CI infrastructure. Built with Python, Click, `coverage.py`, and Jinja2, it delivers immediate insights through HTML and console reports.

## Features

*   **Automatic Test Discovery**: Intelligently scans your codebase structure to locate and identify test files without manual configuration.
*   **Smart Instrumentation**: Injects coverage instrumentation into target modules to accurately track execution paths during test runs.
*   **Comprehensive Reporting**: Generates detailed HTML reports and concise console summaries using Jinja2 templates, highlighting covered and uncovered lines.
*   **Threshold Enforcement**: Validates coverage percentages against configurable minimums, facilitating strict quality gates for local development and CI pipelines.
*   **Git Diff Integration**: Filters coverage metrics to display statistics specifically for new or modified files, ideal for review workflows.
*   **Offline-First Design**: Operates entirely locally without requiring external services, ensuring speed and security.
*   **Extensible CLI**: Built with Click for a robust command-line interface experience.

## Installation

Ensure you have Python 3.8 or higher installed. You can install the tool directly from PyPI:

```bash
pip install local-test-coverage-reporter
```

Or install directly from the source:

```bash
git clone https://github.com/local-test-coverage-reporter/local-test-coverage-reporter.git
cd local-test-coverage-reporter
pip install -e .
```

## Quick Start

Get up and running in minutes. By default, the tool scans the current directory, runs all discovered tests, and generates an HTML report.

```bash
# Run the tool in the root of your project
local-test-coverage-reporter run

# Generate an HTML report and open it automatically
local-test-coverage-reporter report --output=coverage.html --open
```

**Sample Output:**
```text
[INFO] Discovering tests... Found 142 test cases.
[INFO] Instrumenting modules...
[INFO] Running tests... (1.4s)
[SUCCESS] Coverage Report: 85% lines covered.
[SUCCESS] Report generated: ./coverage.html
```

## Usage

### Basic Execution

Run all tests and calculate coverage for the entire project:

```bash
local-test-coverage-reporter run --path ./src --tests ./tests
```

### Enforcing Thresholds

Fail the build if coverage drops below a specific percentage. Useful for pre-commit hooks or CI:

```bash
local-test-coverage-reporter run --threshold 80
```

### Git Diff Mode

Analyze coverage only for files that have changed since the last commit:

```bash
local-test-coverage-reporter run --mode git-diff
```

### Custom Configuration

Use a `local-test-coverage-reporter.json` file in your project root to define defaults:

```json
{
  "target_path": "./src",
  "test_path": "./tests",