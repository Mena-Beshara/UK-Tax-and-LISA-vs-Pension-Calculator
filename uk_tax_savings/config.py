# Tax constants (2025/26 UK rates, England and Northern Ireland)
PA = 12570  # Personal Allowance
BR_END = 50270  # Basic rate ends here for someone with the full allowance
BR_BAND = BR_END - PA  # Basic-rate band: £37,700 of taxable income, always
HR_TRAP_START = 100000  # Allowance starts to taper above this income
AR_START = 125140  # Additional rate on taxable income above this

BR_TAX_RATE = 0.20
HR_TAX_RATE = 0.40
AR_TAX_RATE = 0.45

NI_BR_RATE = 0.08  # NI main rate
NI_HR_RATE = 0.02  # NI rate above the upper earnings limit

# Savings constants
LISA_ANNUAL_CAP = 4000  # Most you can pay into a LISA each year
LISA_BONUS_FACTOR = 1.25  # 25% government bonus, so at most £1,000 a year
WEEKS_IN_YEAR = 52
FEE_FACTOR = 0.99  # 1% yearly fee, applied to the LISA only
LISA_GROWTH_DEFAULT = 0.07  # Default yearly growth for a stocks-and-shares LISA
PENSION_GROWTH_DEFAULT = 0.04  # Default yearly growth for the pension
