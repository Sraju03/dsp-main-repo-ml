
import requests

API_URL = "http://127.0.0.1:8000"


def check_api():
    try:
        response = requests.get(
            f"{API_URL}/health",
            timeout=5
        )
        return response.status_code == 200
    except requests.RequestException:
        return False


def make_prediction(features):
    try:
        response = requests.post(
            f"{API_URL}/predict",
            json={"features": features},
            timeout=15
        )
        response.raise_for_status()
        return response.json()

    except requests.RequestException as error:
        raise RuntimeError(
            f"Prediction API error: {error}"
        ) from error


def get_past_predictions(limit=100):
    try:
        response = requests.get(
            f"{API_URL}/past-predictions",
            params={"limit": limit},
            timeout=10
        )
        response.raise_for_status()
        return response.json()

    except requests.RequestException as error:
        raise RuntimeError(
            f"History API error: {error}"
        ) from error
