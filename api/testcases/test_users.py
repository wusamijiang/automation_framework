import pytest

try:
    import allure
except ImportError:  # pragma: no cover
    allure = None

from api.clients.user_client import UserClient
from common.assertions import assert_equal, assert_json_field, assert_status_code
from common.config_loader import get_env_config
from common.yaml_loader import read_yaml


@pytest.fixture(scope="module")
def user_client() -> UserClient:
    config = get_env_config()
    client = UserClient(config["api_base_url"], timeout=config.get("timeout", 10))
    yield client
    client.close()


def test_get_user_by_id(user_client: UserClient) -> None:
    test_data = read_yaml("data/api/users.yaml")["get_user"]

    if allure:
        allure.dynamic.title("Get user by id")

    response = user_client.get_user(test_data["user_id"])
    assert_status_code(response, test_data["expected_status"])

    payload = response.json()
    assert_json_field(payload, "name", test_data["expected_name"])
    assert_json_field(payload, "email", test_data["expected_email"])


def test_list_users(user_client: UserClient) -> None:
    test_data = read_yaml("data/api/users.yaml")["list_users"]

    if allure:
        allure.dynamic.title("List users")

    response = user_client.list_users()
    assert_status_code(response, test_data["expected_status"])

    payload = response.json()
    assert_equal(isinstance(payload, list), True, "Response payload should be a list")
    assert len(payload) >= test_data["minimum_count"]
