import pandas as pd
from uk_tax_savings.config import (
    LISA_ANNUAL_CAP, LISA_BONUS_FACTOR, WEEKS_IN_YEAR, FEE_FACTOR,
)


def run_savings_projection(age: int, weekly_payments: float, growth_rate: float,
                           relief_rate: float,
                           pension_growth_rate: float | None = None) -> pd.DataFrame:
    """
    Projects a Lifetime ISA (LISA) and a pension from the current age to 60.

    Args:
        age: Age at next birthday.
        weekly_payments: What you pay in each week from take-home pay (£).
        growth_rate: Yearly growth for the LISA, and for the pension unless
            pension_growth_rate is given (0.05 for 5%).
        relief_rate: Pension tax relief rate, your marginal income tax rate
            (0.20 for a basic-rate taxpayer); see pension_relief_rate().
        pension_growth_rate: Optional separate growth rate for the pension.
            Defaults to growth_rate, so the comparison is between two
            products, not two growth rates.

    Not modelled: income tax on pension withdrawals (25% tax-free, the rest
    taxed at your rate in retirement), which would favour the LISA, and
    employer pension contributions, which would favour the pension.

    Returns:
        A pandas DataFrame with 'Age', 'LISA Value' and 'Pension Value'.
    """
    if pension_growth_rate is None:
        pension_growth_rate = growth_rate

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
