import os

import pytest

from common.assertions import assert_db_record
from common.db_client import DBClient


pytestmark = pytest.mark.db


@pytest.mark.skipif(
    os.getenv("RUN_DB_TESTS", "").lower() != "true",
    reason="Set RUN_DB_TESTS=true and configure config/db.yaml to run database tests",
)
def test_query_one_from_mysql() -> None:
    db = DBClient.from_config()
    try:
        record = db.query_one("SELECT 1 AS value")
        assert_db_record(record)
        assert record["value"] == 1
    finally:
        db.close()
