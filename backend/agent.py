from predict import get_risk_score


def evaluate_session(data: dict):

    risk = get_risk_score(data)

    return {
        "risk_score": risk,
        "blocked": risk > 0.6
    }