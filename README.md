# Sales Analytics Dashboard (GCP + BigQuery)

Production-ready starter kit for running sales analytics metrics in **Google BigQuery**, exporting outputs to CSV artifacts, and wiring the project into CI/CD.

## What Was Improved

- Converted the project from static example SQL into a runnable Python package with CLI.
- Added environment-based configuration and validation.
- Added reusable SQL metric templates.
- Added test suite and linting.
- Added Docker image for deployment.
- Added GitHub Actions CI pipeline.

## Repository Structure

```text
.
├── src/sales_analytics/        # Application code (CLI, config, query execution)
├── sql/metrics/                # Metric SQL templates
├── tests/                      # Unit tests
├── .github/workflows/ci.yml    # CI checks (ruff + pytest)
├── Dockerfile                  # Containerized runtime
├── pyproject.toml              # Packaging + dependencies
└── .env.example                # Runtime configuration template
```

## Quick Start

### 1) Configure environment

```bash
cp .env.example .env
# then edit .env with your real values
```

Required settings:

- `GOOGLE_CLOUD_PROJECT`
- `BIGQUERY_DATASET`
- `BIGQUERY_TABLE`

Optional:

- `BIGQUERY_LOCATION` (default `US`)
- `OUTPUT_DIR` (default `outputs`)

### 2) Install dependencies

```bash
python -m pip install -e .[dev]
```

### 3) Validate configuration

```bash
sales-analytics validate-config
```

### 4) Run all metrics

```bash
sales-analytics run-metrics
```

Each metric query writes one CSV file into `OUTPUT_DIR`.

## Available Commands

- `sales-analytics validate-config`
- `sales-analytics run-metrics --sql-dir sql/metrics`

## Local Quality Checks

```bash
make lint
make test
```

## Docker Usage

```bash
docker build -t sales-analytics:latest .
docker run --rm --env-file .env sales-analytics:latest
```

## Production Recommendations

- Use a dedicated BigQuery service account with least-privilege IAM.
- Store secrets in Secret Manager or your CI/CD secret store (not in `.env` committed files).
- Schedule `sales-analytics run-metrics` via Cloud Run Jobs, Cloud Composer, or CI cron.
- Push generated CSV outputs to GCS for downstream dashboards.

## License

MIT
