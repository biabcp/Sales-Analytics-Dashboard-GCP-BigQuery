from dataclasses import dataclass
from pathlib import Path


@dataclass(frozen=True)
class MetricQuery:
    name: str
    sql_file: Path


def discover_metric_queries(sql_dir: Path) -> list[MetricQuery]:
    sql_files = sorted(sql_dir.glob("*.sql"))
    return [MetricQuery(name=f.stem, sql_file=f) for f in sql_files]


def render_query(template: str, *, project: str, dataset: str, table: str) -> str:
    return template.format(project=project, dataset=dataset, table=table)
