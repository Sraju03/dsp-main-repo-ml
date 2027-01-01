
import requests

API_URL = "http://127.0.0.1:8000"

TIMEOUT = 15


def check_api():
    """Check whether FastAPI is running."""
    try:
        response = requests.get(
            f"{API_URL}/health",
            timeout=5
        )

        return response.status_code == 200

    except requests.RequestException:
        return False


def make_prediction(features):
    """Send property features to FastAPI for prediction."""

    try:
        response = requests.post(
            f"{API_URL}/predict",
            json={
                "features": features
            },
            timeout=TIMEOUT
        )

        if not response.ok:
            raise RuntimeError(
                f"Prediction API Error {response.status_code}: "
                f"{response.text}"
            )

        try:
            return response.json()

        except ValueError as error:
            raise RuntimeError(
                "API returned an invalid JSON response."
            ) from error

    except requests.RequestException as error:
        raise RuntimeError(
            f"Prediction API connection error: {error}"
        ) from error


def get_past_predictions(limit=100):
    """Retrieve previous predictions from FastAPI."""

    try:
        response = requests.get(
            f"{API_URL}/past-predictions",
            params={
                "limit": limit
            },
            timeout=10
        )

        if not response.ok:
            raise RuntimeError(
                f"History API Error {response.status_code}: "
                f"{response.text}"
            )

        return response.json()

    except requests.RequestException as error:
        raise RuntimeError(
            f"History API connection error: {error}"
        ) from error

    except ValueError as error:
        raise RuntimeError(
            "History API returned invalid JSON."
        ) from error
