from pathlib import Path

from sales_analytics.metrics import discover_metric_queries, render_query


def test_render_query_replaces_placeholders() -> None:
    template = "SELECT * FROM `{project}.{dataset}.{table}`"
    rendered = render_query(template, project="p", dataset="d", table="t")
    assert rendered == "SELECT * FROM `p.d.t`"


def test_discover_metric_queries_returns_sorted_sql_files(tmp_path: Path) -> None:
    (tmp_path / "b.sql").write_text("SELECT 2", encoding="utf-8")
    (tmp_path / "a.sql").write_text("SELECT 1", encoding="utf-8")

    result = discover_metric_queries(tmp_path)

    assert [m.name for m in result] == ["a", "b"]
