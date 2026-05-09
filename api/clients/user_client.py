from requests import Response

from api.clients.base_client import BaseClient


class UserClient(BaseClient):
    def get_user(self, user_id: int) -> Response:
        return self.get(f"/users/{user_id}")

    def list_users(self) -> Response:
        return self.get("/users")
