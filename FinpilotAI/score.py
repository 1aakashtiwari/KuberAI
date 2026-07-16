"""
score.py

Converts Financial Risk into a Financial Health Score.
The Risk Engine computes risk (0–100).
The Health Score is simply:

Health Score = 100 - Risk
"""


def calculate_health_score(risk):
    """
    Convert financial risk into a financial health score.

    Parameters
    ----------
    risk : float
        Financial Risk (0–100)

    Returns
    -------
    int
        Financial Health Score (0–100)
    """

    # Clamp risk to valid range
    risk = max(0, min(100, risk))

    health_score = 100 - risk

    return round(health_score)