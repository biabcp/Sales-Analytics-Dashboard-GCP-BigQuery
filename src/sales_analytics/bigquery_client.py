import logging
from pathlib import Path

from google.cloud import bigquery

from sales_analytics.config import Settings

logger = logging.getLogger(__name__)


class BigQueryService:
    """Thin wrapper around the BigQuery SDK."""

    def __init__(self, cfg: Settings) -> None:
        self.cfg = cfg
        self.client = bigquery.Client(
            project=cfg.google_cloud_project,
            location=cfg.bigquery_location,
        )

    def run_query_to_csv(self, sql: str, output_path: Path) -> int:
        """Execute a query and persist the result rows to CSV."""
        logger.info("Running query and writing results to %s", output_path)
        job = self.client.query(sql)
        dataframe = job.result().to_dataframe(create_bqstorage_client=False)

        output_path.parent.mkdir(parents=True, exist_ok=True)
        dataframe.to_csv(output_path, index=False)
        return len(dataframe)
