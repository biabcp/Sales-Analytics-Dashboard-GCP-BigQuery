import logging
from pathlib import Path

import typer

from sales_analytics.bigquery_client import BigQueryService
from sales_analytics.config import get_settings
from sales_analytics.metrics import discover_metric_queries, render_query

app = typer.Typer(help="Production-ready sales analytics query runner")

logging.basicConfig(level=logging.INFO, format="%(asctime)s | %(levelname)s | %(message)s")


@app.command()
def validate_config() -> None:
    """Validate environment configuration."""
    typer.echo("Configuration is valid.")
    settings = get_settings()
    typer.echo(f"Project: {settings.google_cloud_project}")
    typer.echo(f"Dataset: {settings.bigquery_dataset}")
    typer.echo(f"Table: {settings.bigquery_table}")


@app.command()
def run_metrics(sql_dir: Path = Path("sql/metrics")) -> None:
    """Execute all metric queries and export CSV artifacts."""
    settings = get_settings()
    service = BigQueryService(settings)
    metrics = discover_metric_queries(sql_dir)

    if not metrics:
        raise typer.BadParameter(f"No SQL files found in {sql_dir}")

    for metric in metrics:
        sql_template = metric.sql_file.read_text(encoding="utf-8")
        sql = render_query(
            sql_template,
            project=settings.google_cloud_project,
            dataset=settings.bigquery_dataset,
            table=settings.bigquery_table,
        )
        output_file = settings.output_dir / f"{metric.name}.csv"
        rows = service.run_query_to_csv(sql, output_file)
        typer.echo(f"{metric.name}: wrote {rows} rows -> {output_file}")


if __name__ == "__main__":
    app()
