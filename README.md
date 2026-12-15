# UK Tax and Savings Calculator

A Streamlit web app that works out UK income tax and National Insurance, and projects a Lifetime ISA (LISA) against a workplace pension from your current age to 60.

![Python](https://img.shields.io/badge/python-3.11-blue.svg)
![Streamlit](https://img.shields.io/badge/streamlit-1.29.0-red.svg)
![License](https://img.shields.io/badge/license-MIT-green.svg)

---

## Key finding: for a basic-rate taxpayer, both start level

> **In short:** for a basic-rate taxpayer, every £1 paid in gets the same 25% added either way: the LISA's 25% government bonus, or 20% pension tax relief (£80 paid in becomes £100). With the same growth and no fees, the two pots are the same at 60. What separates them is everything else: fees, tax on pension withdrawals and employer contributions.

The model's run for a basic-rate taxpayer (£30,000 a year), aged 25, paying £4,000 a year until 50, with 4% growth a year for both:

- **LISA:** £240,471 at 60.
- **Pension:** £308,231 at 60, £67,760 ahead.
- **Why the gap:** the model charges a 1% yearly fee on the LISA and none on the pension. Without that fee, both reach £308,231.
- **Left out:** income tax on pension withdrawals could narrow the gap, and an employer's pension contributions would widen it.

With the app's default rates, 7% a year for the LISA (a stocks-and-shares LISA) and 4% for the pension, the same run gives:

- **LISA:** £478,773 at 60, £170,542 ahead.
- **Pension:** £308,231 at 60.
- **Why the gap:** the LISA grows 3 points a year faster. At 7% for both, the pension leads: £622,102 against £478,773.

If the entire contribution qualifies for higher-rate relief, 40% relief adds 67% to each pound paid in, against the LISA's 25% (see the scenarios below). The Streamlit app runs the same model on your own income, age, payments and growth rates.

### Correction, December 2026

An earlier version of this README said a LISA comes out £419,067 (112.8%) ahead of a pension. That figure grew the LISA faster than the pension's fixed 4% a year without saying how much of the gap came from the two growth rates. The code also let LISA payments go past the £4,000 yearly limit, gave pension relief at the average tax and NI rate instead of the marginal income tax rate, and shrank the basic-rate band for incomes over £100,000. The three code errors are fixed, with tests in `tests/`. Both growth rates are now stated and can be changed in the app, and the old figure is withdrawn.

### Assumptions

- **Growth:** 7% a year for the LISA and 4% for the pension by default. You can set each one in the app.
- **LISA:** payments up to £4,000 a year get the 25% bonus (at most £1,000); anything above £4,000 isn't counted in the LISA. The first deposit has no fee. Every subsequent year the model deducts 1% after growth and any new deposit.
- **Pension:** relief at your marginal income tax rate (20%, 40% or 45%), and at least 20%, as relief-at-source schemes add for non-taxpayers. No fee. The model applies one rate even if the payment crosses bands. It uses 40% in the allowance taper and ignores any restored allowance.
- **Both:** each birthday records the previous year’s 52 payments as one deposit. The last deposit at age 50 represents the year aged 49. Growth then continues until 60. No inflation adjustment.
- **Not modelled:** tax on pension withdrawals, employer contributions, salary sacrifice, the LISA's 25% early withdrawal charge, and pension earnings limits and annual allowances.

---

## Why I built it

I'm a data scientist with an interest in personal finance. This project started with one question: **For long-term savings in the UK, is a Lifetime ISA (LISA) superior due to its tax-free withdrawals, or does a workplace pension win with upfront tax relief?**

I couldn't find a clear answer online, so I built my own model to work it out.

### From Excel to a web app

**1. Research & Data Gathering**

I began by gathering verifiable data from official sources:

- **UK Tax Bands (2025/26)** from [GOV.UK](https://www.gov.uk/income-tax-rates):
  - Personal Allowance: up to £12,570 at 0%
  - Basic Rate: £12,571 to £50,270 at 20%
  - Higher Rate: £50,271 to £125,140 at 40%
  - Additional Rate: over £125,140 at 45%

- **National Insurance Rates** (employee contributions):
  - 0% up to £12,570/year
  - 8% on earnings between £12,571 and £50,270
  - 2% above £50,270

- **Historical Returns Research**:
  - UK workplace pensions: 5-8% annual growth over recent five-year periods (PensionBee, September 2024)
  - Cash LISAs: top rates above 4% AER (Moneyfacts, November 17, 2025)
  - Stocks-and-shares LISAs: can match market returns of 5-7% historically

- **LISA Rules** (HMRC guidelines):
  - Annual contribution cap: £4,000
  - Government bonus: 25% (up to £1,000 free per year)
  - [LISA rules](https://www.gov.uk/lifetime-isa) require a first payment from age 18 and before age 40. Payments stop at 50.

**2. Prototyping in Excel**

I organized my thoughts in Excel first, building a predictive model with formulas for:
- Compound growth calculations
- Tax breakdowns (including personal allowance tapering over £100,000)
- 1% LISA management fee approximation
- Projections from current age to 60

This helped me ask critical questions:
- How do varying interest rates impact outcomes?
- What visualizations best highlight differences?
- Which factors have the most significant effect on long-term savings?

I experimented with different chart types:
- Bar charts for interval comparisons
- Line graphs for growth trends
- Pie charts for income distribution

**3. Migration to Python & Jupyter**

To sharpen my Python skills and make the model dynamic, I migrated everything to a Jupyter Notebook using:
- **Pandas** for data handling and manipulation
- **Matplotlib/Seaborn** for static visualizations
- **Plotly** for interactive charts
- **NumPy** for efficient numerical computations

This let users put in their own figures:
- Income level
- Current age
- Weekly contributions (e.g., £50 for partial max)
- Expected growth rates for the LISA and the pension (e.g., 7% and 4%)

The result: customized projections and interactive visualizations tailored to individual circumstances.

**4. Production Web Application**

After refining the model and receiving encouragement from my mentor, I built this production-ready Streamlit application. This step taught me:
- Better code structure and modularization
- Error handling and input validation
- Creating intuitive user interfaces
- Deploying data science solutions for real-world use

The goal: make this simple yet powerful tool accessible to everyone, not just those familiar with Python or data analysis.

## How to read the comparison

A £100 gross pension contribution costs £80 at 20% relief or £60 if all of it qualifies for 40% relief and the extra relief is claimed. The model assumes all relief goes into the pot. In practice the amount eligible for the higher rate depends on how much income was taxed at that rate. See [HMRC's pension relief guidance](https://www.gov.uk/tax-on-your-private-pension/pension-tax-relief).

The balances are before withdrawal tax. Above the LISA cap the pension gets a larger share of the budget. The model leaves the remaining cash out of the LISA balance. It cannot tell you which product to choose.

## Features

### Tax calculation
- **Accurate UK Tax Bands**: Uses 2025/26 tax rates for England and Northern Ireland
- **Personal Allowance Tapering**: Automatically calculates PA erosion for high earners (£100,000+)
- **National Insurance**: Estimates employee contributions using annual thresholds
- **Effective Tax Rate**: Shows income tax plus employee NI divided by gross pay
- **Visual Breakdown**: Interactive pie chart showing income distribution

### Savings projection
- **LISA vs Pension Comparison**: Side-by-side comparison of both savings vehicles
- **Tax relief**: pension tax relief at your marginal income tax rate (at least 20%)
- **LISA government bonus**: 25% on up to £4,000 a year, so at most £1,000
- **Separate growth rates**: 7% for the LISA and 4% for the pension by default, each adjustable. Set them equal to compare the products alone
- **Compound Growth**: Projects growth from current age to 60
- **Interactive Charts**: 
  - Plotly interactive line charts with hover details
  - Seaborn static charts with 5-year interval markers
  - Downloadable CSV data export

### Interface
- **Responsive Design**: Works on desktop and mobile devices
- **Real-time Updates**: All calculations update instantly as you adjust inputs
- **Tabbed Interface**: Organized display of tax analysis, projections, and raw data
- **Input Validation**: Prevents invalid entries and provides helpful tooltips

## How it works

### Tax calculation logic
The calculator implements the UK tax system with the following bands (2025/26):

| Income Range | Tax Rate | Notes |
|-------------|----------|-------|
| £0 - £12,570 | 0% | Personal Allowance |
| £12,571 - £50,270 | 20% | Basic Rate |
| £50,271 - £125,140 | 40% | Higher Rate |
| £125,140+ | 45% | Additional Rate |

**Special Rules:**
- Personal Allowance reduces by £1 for every £2 earned over £100,000
- National Insurance: 8% on £12,571-£50,270, then 2% above
- The bands apply to taxable income, so the basic-rate band stays £37,700 when the allowance tapers
- Uses the rates for England and Northern Ireland (Scotland has its own)

### LISA calculation
A Lifetime ISA is designed for first-time homebuyers and retirement savings:

- **Government Bonus**: 25% on contributions up to £4,000/year (max £1,000 bonus)
- **Contribution Period**: From age 18-50
- **Growth Period**: Continues growing until age 60
- **Growth rate**: 7% a year by default
- **Management fee** applies to the LISA only. The first deposit is fee-free. In later years the model takes 1% after growth and any new deposit.
- **Yearly cap**: payments above £4,000 a year (£76.92 a week) are not counted in the LISA

**LISA balance at each birthday**
```
Annual deposit = min(Weekly payment × 52, £4,000) × 1.25
First birthday in the projection = Annual deposit
Later birthdays through age 50 = (Previous balance × (1 + Growth rate) + Annual deposit) × 0.99
Ages 51 to 60 = Previous balance × (1 + Growth rate) × 0.99
```

At £4,000 a year the opening balance is £5,000. With 7% growth and another £5,000 deposit, the next balance is (£5,000 × 1.07 + £5,000) × 0.99 = £10,246.50.

### Pension calculation
Workplace pensions benefit from automatic tax relief:

- **Tax relief**: at your marginal income tax rate, and at least 20%
  - Basic rate (20%): £80 contribution → £100 in pension
  - Higher rate (40%): £80 contribution → £133.33 effective (via self-assessment)
  - Additional rate (45%): £80 contribution → £145.45 effective
- **Contribution Period**: From current age to 50
- **Growth rate**: 4% a year by default, set separately from the LISA
- **Fees**: none in the model
- **Access**: Can access from age 55 (increasing to 57 in 2028)

**Formula**:
```
Pension Contribution = Weekly Payment × 52 / (1 - Relief Rate)
```

## Installation

### Prerequisites
- Python 3.11 (the version the hosted app uses)
- pip (Python package manager)

### Setup

1. **Clone the repository**
```bash
git clone https://github.com/Mena-Beshara/UK-Tax-and-LISA-vs-Pension-Calculator.git
cd UK-Tax-and-LISA-vs-Pension-Calculator
```

2. **Create a virtual environment** (recommended)
```bash
# Windows
python -m venv venv
venv\Scripts\activate

# macOS/Linux
python3 -m venv venv
source venv/bin/activate
```

3. **Install dependencies**
```bash
pip install -r requirements.txt
```

4. **Run the application**
```bash
# Using Python module syntax (recommended)
python -m streamlit run uk_tax_savings/app.py

# Or using streamlit directly
streamlit run uk_tax_savings/app.py
```

5. **Access the app**
Open your browser and navigate to:
```
http://localhost:8501
```

### Web app access

**Not familiar with Python?** No problem! I've built a web version that runs in your browser, with nothing to install.

**Contact me for access**: MenaBeshara60@gmail.com

Simply send me an email, and I'll provide you with the link to the hosted application where you can start calculating immediately!

## Project structure

```
uk-tax-savings-calculator/
├── uk_tax_savings/
│   ├── __init__.py              # Package initialization
│   ├── app.py                   # Main Streamlit application
│   ├── config.py                # Tax rates and constants
│   ├── tax_calculator.py        # Tax and NI calculation logic
│   ├── plots.py                 # Visualization functions
│   ├── modeling/
│   │   ├── __init__.py
│   │   └── predict.py           # Savings projection model
│   ├── dataset.py               # Placeholder for data functions
│   └── features.py              # Placeholder for feature engineering
├── tests/                       # pytest tests for the tax and savings logic
├── requirements.txt             # Python dependencies
├── pyproject.toml              # Project metadata
├── setup.cfg                   # Linting configuration
├── README.md                   # This file
└── Makefile                    # Build commands (optional)
```

## Usage guide

### Basic usage

1. **Enter Your Income**: Input your gross annual income in the sidebar
2. **Set Your Age**: Enter your current age (18-49 for LISA contributions)
3. **Choose Weekly Contribution**: Decide how much you can save per week
4. **Set Expected Growth**: one rate for the LISA (default 7%) and one for the pension (default 4%)
5. **Review Results**: Switch between tabs to see tax breakdown, projections, and raw data

### Example scenarios
Figures from the model at 60, after the December 2026 fixes. Each scenario uses the same growth rate for both accounts.

#### Scenario 1: basic-rate taxpayer
- Income: £35,000
- Age: 25
- Weekly Contribution: £50
- Expected growth: 5%

**Result**: LISA £196,192, pension £252,663. Both get the same 25% uplift, so the gap is the 1% fee the model charges the LISA. Tax on pension withdrawals, not modelled, could narrow it.

#### Scenario 2: higher-rate taxpayer
- Income: £75,000
- Age: 30
- Weekly Contribution: £76.92 (£3,999.84 per year)
- Expected growth: 6%

**Result**: LISA £263,609, pension £439,165. 40% relief adds 67% to each pound paid in, against the LISA's 25%.

#### Scenario 3: additional-rate taxpayer
- Income: £150,000
- Age: 35
- Weekly Contribution: £100
- Expected growth: 7%

**Result**: LISA £204,086, pension £467,363. 45% relief, and the LISA only takes the first £4,000 a year of the £5,200 paid in.

### Reading the results

**Tax Analysis Tab:**
- Shows your effective tax rate (total deductions as % of income)
- Visualizes where your money goes (take-home, tax, NI)
- Useful for understanding your true tax burden

**Savings Projection Tab:**
- Compare final values at age 60
- See when each investment overtakes the other
- Understand the impact of contribution periods vs growth periods
- Interactive charts allow you to hover for exact values

**Data Table Tab:**
- Download full year-by-year breakdown
- Useful for detailed financial planning
- Can import into Excel/Google Sheets for further analysis

## Configuration

### Changing tax rates
Edit `uk_tax_savings/config.py`:

```python
# Tax constants (2025/26 UK rates)
PA = 12570                    # Personal Allowance
BR_END = 50270               # Basic rate ends here with the full allowance
BR_BAND = BR_END - PA        # Basic-rate band: £37,700 of taxable income
HR_TRAP_START = 100000       # Start of PA erosion
AR_START = 125140            # Additional Rate start

BR_TAX_RATE = 0.20           # Basic Rate: 20%
HR_TAX_RATE = 0.40           # Higher Rate: 40%
AR_TAX_RATE = 0.45           # Additional Rate: 45%
```

### Changing savings assumptions
```python
LISA_ANNUAL_CAP = 4000       # Most you can pay into a LISA each year
LISA_BONUS_FACTOR = 1.25     # 25% government bonus
FEE_FACTOR = 0.99            # 1% yearly fee, LISA only
LISA_GROWTH_DEFAULT = 0.07   # Default LISA growth
PENSION_GROWTH_DEFAULT = 0.04  # Default pension growth
```

## Limitations and disclaimers

**IMPORTANT**: This is an illustrative data science tool with limitations. This calculator provides **estimates only** and does not account for:

- Student loan repayments (Plan 1, 2, 4, or Postgraduate)
- Pension salary sacrifice arrangements
- Scottish income tax rates (which differ from England/Wales/NI)
- Welsh income tax rates (minimal differences)
- Marriage allowance transfers
- Childcare vouchers or other salary sacrifice schemes
- Dividend income tax
- Capital gains tax
- Inflation adjustments
- Future changes in tax policy or rates
- Employer pension contributions (beyond tax relief)
- Income tax on pension withdrawals, which could favour the LISA
- Pension fees (the model takes a 1% yearly fee from the LISA only)
- LISA withdrawal penalties (25% if withdrawn before 60 for non-qualifying reasons)

**Important Notes:**
- LISA withdrawals before 60 (except for first home purchase or terminal illness) incur a 25% penalty
- Pension access rules may change (currently 55, rising to 57 in 2028)
- Investment returns are not guaranteed and can be negative
- Past performance does not indicate future results

**Legal disclaimer**: This tool is for educational and planning purposes only. It is NOT financial advice. Always check [GOV.UK](https://www.gov.uk/) for the most current tax information and consult with a qualified financial advisor before making investment decisions. Do your own research.

## Development

### Running tests
```bash
# Install development dependencies
pip install pytest pytest-cov

# Run tests
pytest tests/
```

### Code formatting
```bash
# Install black
pip install black

# Format code
black uk_tax_savings/
```

### Linting
```bash
# Install flake8
pip install flake8

# Run linter
flake8 uk_tax_savings/
```

## Contributing

Contributions are welcome! This is a learning project, and I'm eager to collaborate with other data scientists and developers interested in fintech applications.

### How to contribute

1. Fork the repository
2. Create a feature branch (`git checkout -b feature/amazing-feature`)
3. Commit your changes (`git commit -m 'Add amazing feature'`)
4. Push to the branch (`git push origin feature/amazing-feature`)
5. Open a Pull Request

### Areas for contribution
- Scottish/Welsh tax rate support
- Student loan repayment calculations
- Salary sacrifice modeling
- Mobile responsiveness improvements
- Additional chart types
- Historical data tracking
- Multi-year comparison tools
- Inflation adjustment features
- API development for programmatic access

## Get in touch

I'd like to hear from anyone working on personal finance or data science.

**Interested in discussing:**
- LISA vs. Pension strategies
- Data science in personal finance
- Financial modeling techniques
- Streamlit application development
- Open-source collaboration

**Reach out:**
- Email: MenaBeshara60@gmail.com
- GitHub: (https://github.com/Mena-Beshara)
- LinkedIn: https://www.linkedin.com/in/mena-beshara/

**Thoughts on LISA vs. pension? Get in touch.**

## License

This project is licensed under the MIT License - see the LICENSE file for details.

## Author

**Mena Beshara**
- Email: MenaBeshara60@gmail.com
- Role: Data scientist, forecasting and personal finance

## Acknowledgements

- Special thanks to my mentor who encouraged me to publish this project
- Built with [Streamlit](https://streamlit.io/) - making data science applications accessible
- Visualization powered by [Plotly](https://plotly.com/) and [Seaborn](https://seaborn.pydata.org/)
- Data manipulation with [Pandas](https://pandas.pydata.org/) and [NumPy](https://numpy.org/)
- Project structure inspired by [Cookiecutter Data Science](https://drivendata.github.io/cookiecutter-data-science/)
- UK tax information from [GOV.UK](https://www.gov.uk/income-tax-rates)
- LISA information from [Money Helper](https://www.moneyhelper.org.uk/)
- Pension data from [PensionBee](https://www.pensionbee.com/)
- LISA rates from [Moneyfacts](https://moneyfacts.co.uk/)

## Support and feedback

If you encounter any issues, have questions, or want to provide feedback:

1. **Check existing issues**: Browse the [Issues](https://github.com/Mena-Beshara) page
2. **Create a new issue**: Provide detailed description of the problem or suggestion
3. **Email directly**: MenaBeshara60@gmail.com
4. **Request web app access**: If you're not familiar with Python, contact me for the hosted version

**Your feedback helps improve this tool for everyone!**


## Further reading

### Official UK tax and savings information
- [GOV.UK - Income Tax Rates](https://www.gov.uk/income-tax-rates)
- [GOV.UK - National Insurance Rates](https://www.gov.uk/national-insurance-rates-letters)
- [HMRC - Tax Relief on Pensions](https://www.gov.uk/tax-on-your-private-pension/pension-tax-relief)

### LISA Information
- [Money Helper - Lifetime ISA](https://www.moneyhelper.org.uk/en/savings/types-of-savings/lifetime-isas)
- [Which? - Lifetime ISA Guide](https://www.which.co.uk/money/savings-and-isas/isas/lifetime-isas-explained)
- [Moneyfacts - LISA Rates](https://moneyfacts.co.uk/savings-accounts/lifetime-isas/)

### Pension Information
- [Money Helper - Workplace Pensions](https://www.moneyhelper.org.uk/en/pensions-and-retirement/building-your-retirement-pot/workplace-pensions)
- [Pension Wise - Free Guidance](https://www.pensionwise.gov.uk/)
- [PensionBee - Performance Data](https://www.pensionbee.com/)

### Data science and visualisation
- [Streamlit Documentation](https://docs.streamlit.io/)
- [Plotly Python](https://plotly.com/python/)
- [Seaborn Tutorial](https://seaborn.pydata.org/tutorial.html)
- [Pandas User Guide](https://pandas.pydata.org/docs/user_guide/index.html)

---
