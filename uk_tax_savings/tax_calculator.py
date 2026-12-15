from uk_tax_savings.config import (
    PA, BR_BAND, HR_TRAP_START, AR_START,
    BR_TAX_RATE, HR_TAX_RATE, AR_TAX_RATE,
    NI_BR_RATE, NI_HR_RATE,
)


def personal_allowance_for(income_pre_tax: float) -> float:
    """Personal Allowance after the taper: £1 lost for every £2 over £100,000."""
    if income_pre_tax <= HR_TRAP_START:
        return PA
    return max(0, PA - (income_pre_tax - HR_TRAP_START) / 2)


def calculate_tax_and_ni(income_pre_tax: float) -> dict:
    """
    Calculates UK Income Tax and employee National Insurance (NI) from gross
    yearly income, using 2025/26 bands for England and Northern Ireland.
    Does not include Scottish or Welsh rates or pension contributions.
    """
    # --- 1. Personal Allowance and taxable income ---
    personal_allowance = personal_allowance_for(income_pre_tax)
    taxable_income = max(0, income_pre_tax - personal_allowance)

    # --- 2. Income Tax ---
    # The bands apply to taxable income. The basic-rate band stays £37,700
    # when the allowance tapers, so a smaller allowance moves more income
    # into the higher rate, not out of the basic rate.
    basic = min(taxable_income, BR_BAND)
    higher = max(0, min(taxable_income, AR_START) - BR_BAND)
    additional = max(0, taxable_income - AR_START)
    tax = basic * BR_TAX_RATE + higher * HR_TAX_RATE + additional * AR_TAX_RATE

    # --- 3. National Insurance ---
    # 8% between £12,570 and £50,270, 2% above. The NI thresholds don't taper.
    ni_eligible_income = max(0, income_pre_tax - PA)
    national_insurance = (min(ni_eligible_income, BR_BAND) * NI_BR_RATE
                          + max(0, ni_eligible_income - BR_BAND) * NI_HR_RATE)

    # --- 4. Totals ---
    income_after_tax = income_pre_tax - tax - national_insurance
    total_deductions = tax + national_insurance
    tax_percentage = total_deductions / income_pre_tax if income_pre_tax > 0 else 0

    return {
        "tax": tax,
        "national_insurance": national_insurance,
        "income_after_tax": income_after_tax,
        "total_deductions": total_deductions,
        "tax_percentage": tax_percentage,
    }


def marginal_tax_rate(income_pre_tax: float) -> float:
    """
    Income tax band rate on the last pound earned: 0, 20%, 40% or 45%.
    Between £100,000 and £125,140 the allowance taper makes the real rate
    60%; this returns the 40% band rate there.
    """
    taxable_income = income_pre_tax - personal_allowance_for(income_pre_tax)
    if taxable_income <= 0:
        return 0.0
    if taxable_income <= BR_BAND:
        return BR_TAX_RATE
    if taxable_income <= AR_START:
        return HR_TAX_RATE
    return AR_TAX_RATE


def pension_relief_rate(income_pre_tax: float) -> float:
    """
    Pension tax relief rate: the marginal income tax rate, and at least the
    20% basic rate, which relief-at-source schemes add even for non-taxpayers
    (on up to £3,600 a year gross, a cap this model doesn't apply).
    Higher and additional-rate relief above 20% is claimed through self
    assessment.
    """
    return max(BR_TAX_RATE, marginal_tax_rate(income_pre_tax))
