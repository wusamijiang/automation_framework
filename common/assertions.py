from typing import Any


def assert_equal(actual: Any, expected: Any, message: str | None = None) -> None:
    assert actual == expected, message or f"Expected {expected!r}, got {actual!r}"


def assert_contains(container: Any, expected: Any, message: str | None = None) -> None:
    assert expected in container, message or f"Expected {expected!r} to be in {container!r}"


def assert_status_code(response: Any, expected_status: int) -> None:
    actual_status = response.status_code
    assert actual_status == expected_status, (
        f"Expected status code {expected_status}, got {actual_status}. "
        f"Response body: {response.text}"
    )


def assert_json_field(payload: dict[str, Any], field: str, expected: Any) -> None:
    assert field in payload, f"Field '{field}' not found in response: {payload}"
    assert payload[field] == expected, f"Expected {field}={expected!r}, got {payload[field]!r}"


def assert_db_record(record: dict[str, Any] | None, message: str = "Database record not found") -> None:
    assert record is not None, message
