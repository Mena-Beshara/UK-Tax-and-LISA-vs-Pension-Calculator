import pandas as pd
from uk_tax_savings.config import (
    LISA_ANNUAL_CAP, LISA_BONUS_FACTOR, WEEKS_IN_YEAR, FEE_FACTOR,
    PENSION_GROWTH_DEFAULT,
)


def run_savings_projection(age: int, weekly_payments: float, growth_rate: float,
                           relief_rate: float,
                           pension_growth_rate: float = PENSION_GROWTH_DEFAULT) -> pd.DataFrame:
    """
    Projects a Lifetime ISA (LISA) and a pension from the current age to 60.

    Args:
        age: Age at next birthday.
        weekly_payments: What you pay in each week from take-home pay (£).
        growth_rate: Yearly growth for the LISA (0.07 for 7%, the app's
            default for a stocks-and-shares LISA).
        relief_rate: Pension tax relief rate, your marginal income tax rate
            (0.20 for a basic-rate taxpayer); see pension_relief_rate().
        pension_growth_rate: Yearly growth for the pension (default 0.04).
            Set it equal to growth_rate to compare the products alone.

    Not modelled: income tax on pension withdrawals or employer
    contributions. One relief rate applies to the full payment.

    Returns:
        A pandas DataFrame with 'Age', 'LISA Value' and 'Pension Value'.
    """
    lisa_years_contrib = 51 - age
    if lisa_years_contrib <= 0:
        return pd.DataFrame({'Age': [], 'LISA Value': [], 'Pension Value': []})

    additional_years_growth = 10

    annual_contribution = weekly_payments * WEEKS_IN_YEAR
    # LISA payments are capped at £4,000 a year, so the bonus is at most £1,000.
    lisa_annual_contribution = (min(annual_contribution, LISA_ANNUAL_CAP)
                                * LISA_BONUS_FACTOR)
    # Relief at source: at 20% relief, an £80 payment becomes £100.
    pension_annual_contribution = annual_contribution / (1 - relief_rate)

    lisa_values = [lisa_annual_contribution]
    pension_values = [pension_annual_contribution]

    for i in range(1, lisa_years_contrib):
        lisa_values.append(
            (lisa_values[i - 1] * (1 + growth_rate) + lisa_annual_contribution)
            * FEE_FACTOR)
        pension_values.append(
            pension_values[i - 1] * (1 + pension_growth_rate)
            + pension_annual_contribution)

    # From 50 to 60: growth only, no new payments.
    for _ in range(additional_years_growth):
        lisa_values.append(lisa_values[-1] * (1 + growth_rate) * FEE_FACTOR)
        pension_values.append(pension_values[-1] * (1 + pension_growth_rate))

    all_years = list(range(age, age + lisa_years_contrib + additional_years_growth))

    return pd.DataFrame({
        'Age': all_years,
        'LISA Value': lisa_values,
        'Pension Value': pension_values,
    })
