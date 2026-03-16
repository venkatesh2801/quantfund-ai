from database import get_connection


SCORING = {
    "age_group": {
        "18-25": 3,
        "26-35": 3,
        "36-50": 2,
        "50+": 1,
    },
    "investment_horizon": {
        "short": 1,
        "medium": 2,
        "long": 3,
    },
    "risk_tolerance": {
        "low": 1,
        "medium": 2,
        "high": 3,
    },
    "investment_goal": {
        "savings": 1,
        "education": 2,
        "retirement": 2,
        "wealth": 3,
    },
}


def calculate_risk_profile(answers: dict) -> str:
    """Score questionnaire answers and classify user risk profile."""
    total = 0
    total += SCORING["age_group"].get(answers["age_group"], 2)
    total += SCORING["investment_horizon"].get(answers["investment_horizon"], 2)
    total += SCORING["risk_tolerance"].get(answers["risk_tolerance"], 2)
    total += SCORING["investment_goal"].get(answers["investment_goal"], 2)

    if total <= 5:
        return "Conservative"
    elif total <= 9:
        return "Moderate"
    else:
        return "Aggressive"


def get_profile_description(profile: str) -> str:
    """Return a description for each risk profile."""
    descriptions = {
        "Conservative": "You prefer stability and capital preservation. You are comfortable with lower returns in exchange for reduced risk. Suitable for short-term goals or risk-averse investors.",
        "Moderate": "You seek a balance between growth and safety. You can tolerate some market fluctuations for potentially higher returns. Good for medium-term investment horizons.",
        "Aggressive": "You are focused on maximum growth and can handle significant market volatility. You have a long investment horizon and are willing to take higher risks for higher rewards.",
    }
    return descriptions.get(profile, "")


def save_profile(answers: dict, risk_profile: str) -> int:
    """Save user profile to database and return profile ID."""
    conn = get_connection()
    cursor = conn.cursor()
    cursor.execute(
        """INSERT INTO user_profiles (name, email, age_group, investment_horizon, risk_tolerance, investment_goal, risk_profile)
           VALUES (?, ?, ?, ?, ?, ?, ?)""",
        (
            answers["name"],
            answers.get("email", ""),
            answers["age_group"],
            answers["investment_horizon"],
            answers["risk_tolerance"],
            answers["investment_goal"],
            risk_profile,
        ),
    )
    conn.commit()
    profile_id = cursor.lastrowid
    conn.close()
    return profile_id


def get_profile_by_id(profile_id: int) -> dict:
    """Retrieve a saved profile by ID."""
    conn = get_connection()
    cursor = conn.cursor()
    cursor.execute("SELECT * FROM user_profiles WHERE id = ?", (profile_id,))
    row = cursor.fetchone()
    conn.close()
    if row is None:
        return None
    return dict(row)
