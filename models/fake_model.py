
import random


def predict(features: dict) -> float:
    """
    Fake regression model.

    Args:
        features: Input features for prediction.

    Returns:
        A random numerical prediction.
    """

    prediction = random.uniform(0, 1000)

    return round(prediction, 2)
