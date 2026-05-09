from collections.abc import Mapping
from typing import Any
from urllib.parse import quote_plus

from sqlalchemy import create_engine, text
from sqlalchemy.engine import Engine

from common.config_loader import load_db_config
from common.logger import get_logger


class DBClient:
    def __init__(self, db_config: Mapping[str, Any] | None = None, url: str | None = None) -> None:
        self.logger = get_logger(self.__class__.__name__)
        self.db_config = dict(db_config or {})
        self.url = url or self._build_mysql_url(self.db_config)
        self.engine: Engine = create_engine(self.url, pool_pre_ping=True)

    @classmethod
    def from_config(cls, name: str = "mysql") -> "DBClient":
        db_configs = load_db_config()
        if name not in db_configs:
            raise KeyError(f"Database config '{name}' not found")
        return cls(db_configs[name])

    @staticmethod
    def _build_mysql_url(db_config: Mapping[str, Any]) -> str:
        user = quote_plus(str(db_config["user"]))
        password = quote_plus(str(db_config["password"]))
        host = db_config.get("host", "127.0.0.1")
        port = db_config.get("port", 3306)
        database = db_config["database"]
        charset = db_config.get("charset", "utf8mb4")
        return f"mysql+pymysql://{user}:{password}@{host}:{port}/{database}?charset={charset}"

    def query_one(self, sql: str, params: Mapping[str, Any] | None = None) -> dict[str, Any] | None:
        self.logger.info("Execute query_one: %s", sql)
        with self.engine.connect() as connection:
            result = connection.execute(text(sql), params or {})
            row = result.mappings().first()
            return dict(row) if row else None

    def query_all(self, sql: str, params: Mapping[str, Any] | None = None) -> list[dict[str, Any]]:
        self.logger.info("Execute query_all: %s", sql)
        with self.engine.connect() as connection:
            result = connection.execute(text(sql), params or {})
            return [dict(row) for row in result.mappings().all()]

    def execute(self, sql: str, params: Mapping[str, Any] | None = None) -> int:
        self.logger.info("Execute SQL: %s", sql)
        with self.engine.begin() as connection:
            result = connection.execute(text(sql), params or {})
            return result.rowcount

    def close(self) -> None:
        self.engine.dispose()
