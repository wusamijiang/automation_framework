from typing import Any
from urllib.parse import urljoin

import requests
from requests import Response, Session

from common.logger import get_logger

try:
    import allure
except ImportError:  # pragma: no cover
    allure = None


class BaseClient:
    def __init__(
        self,
        base_url: str,
        default_headers: dict[str, str] | None = None,
        timeout: int = 10,
    ) -> None:
        self.base_url = base_url.rstrip("/") + "/"
        self.timeout = timeout
        self.session: Session = requests.Session()
        self.session.headers.update(default_headers or {})
        self.logger = get_logger(self.__class__.__name__)

    def request(self, method: str, path: str, **kwargs: Any) -> Response:
        url = urljoin(self.base_url, path.lstrip("/"))
        kwargs.setdefault("timeout", self.timeout)

        self.logger.info("%s %s", method.upper(), url)
        response = self.session.request(method=method, url=url, **kwargs)
        self.logger.info("Response %s: %s", response.status_code, response.text[:500])

        if allure:
            allure.attach(f"{method.upper()} {url}", name="request", attachment_type=allure.attachment_type.TEXT)
            allure.attach(response.text, name="response", attachment_type=allure.attachment_type.JSON)

        return response

    def get(self, path: str, **kwargs: Any) -> Response:
        return self.request("GET", path, **kwargs)

    def post(self, path: str, **kwargs: Any) -> Response:
        return self.request("POST", path, **kwargs)

    def put(self, path: str, **kwargs: Any) -> Response:
        return self.request("PUT", path, **kwargs)

    def delete(self, path: str, **kwargs: Any) -> Response:
        return self.request("DELETE", path, **kwargs)

    def close(self) -> None:
        self.session.close()
