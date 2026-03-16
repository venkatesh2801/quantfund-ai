import numpy as np
from services.analytics import get_all_metrics


def simulate_growth(fund_name: str, amount: float, years: int) -> dict:
    """
    Simulate portfolio growth based on fund's historical CAGR.
    Returns monthly projected values.
    """
    metrics = get_all_metrics(fund_name)
    cagr = metrics["cagr"]

    monthly_rate = (1 + cagr) ** (1 / 12) - 1
    total_months = years * 12

    monthly_values = [round(amount, 2)]
    monthly_labels = ["Month 0"]

    current_value = amount
    for month in range(1, total_months + 1):
        current_value *= (1 + monthly_rate)
        monthly_values.append(round(current_value, 2))
        if month % 12 == 0:
            monthly_labels.append(f"Year {month // 12}")
        else:
            monthly_labels.append(f"Month {month}")

    final_value = round(current_value, 2)

    return {
        "fund": fund_name,
        "initial_amount": amount,
        "years": years,
        "cagr": cagr,
        "monthly_values": monthly_values,
        "monthly_labels": monthly_labels,
        "final_value": final_value,
    }
