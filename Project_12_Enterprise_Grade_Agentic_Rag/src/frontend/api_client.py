import httpx

from src.frontend.config import get_backend_url


class APIClient:

    def __init__(self):
        self.base_url = get_backend_url()

    def get(self, endpoint: str) -> dict:
        if not self.base_url:
            return {
                "status": "not_configured",
                "message": "BACKEND_URL is not configured",
            }

        try:
            with httpx.Client(timeout=10) as client:
                response = client.get(
                    f"{self.base_url}{endpoint}"
                )

            response.raise_for_status()

            data = response.json()

            if not isinstance(data, dict):
                return {
                    "status": "error",
                    "message": "Unexpected API response",
                }

            return data

        except httpx.HTTPStatusError as exc:
            return {
                "status": "error",
                "http_status": exc.response.status_code,
                "message": "Backend returned an HTTP error",
            }

        except httpx.RequestError:
            return {
                "status": "unavailable",
                "message": "Backend connection failed",
            }

        except ValueError:
            return {
                "status": "error",
                "message": "Invalid JSON response",
            }