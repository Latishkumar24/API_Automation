import logging
import requests
from config.settings import REQUEST_TIMEOUT

logger = logging.getLogger("api")

class APIClient:
    # Central reusable HTTP client
    def __init__(self, base_url):
        self.base_url = base_url.rstrip("/")
        self.session = requests.Session()
        self.session.headers.update({
            "Content-Type": "application/json",
            "Accept": "application/json"
        })

    def request(self, method, endpoint, **kwargs):
        url = f"{self.base_url}/{endpoint.lstrip('/')}"
        timeout = kwargs.pop("timeout", REQUEST_TIMEOUT)
        logger.info("%s %s", method.upper(), url)
        response = self.session.request(
            method=method.upper(), url=url, timeout=timeout, **kwargs
        )
        logger.info("Status=%s elapsed=%.3fs",
                    response.status_code, response.elapsed.total_seconds())
        return response

    def get(self, endpoint, **kwargs):
        return self.request("GET", endpoint, **kwargs)

    def post(self, endpoint, **kwargs):
        return self.request("POST", endpoint, **kwargs)

    def put(self, endpoint, **kwargs):
        return self.request("PUT", endpoint, **kwargs)

    def patch(self, endpoint, **kwargs):
        return self.request("PATCH", endpoint, **kwargs)

    def delete(self, endpoint, **kwargs):
        return self.request("DELETE", endpoint, **kwargs)

    def close(self):
        self.session.close()
