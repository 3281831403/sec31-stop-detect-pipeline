"""sec31-stop-detect-pipeline: a geographic-data pipeline with exactness, work, size, agreement,
refusal and determinism targets."""

from . import cache, index, ingest, query, report
from .pipeline import Pipeline, run

__all__ = ["Pipeline", "run", "cache", "index", "ingest", "query", "report"]
