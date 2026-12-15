import pytest

from uk_tax_savings.modeling.predict import run_savings_projection

WEEKLY_4000 = 4_000 / 52


def first_year(weekly, relief_rate=0.20, growth=0.05):
    df = run_savings_projection(age=26, weekly_payments=weekly,
                                growth_rate=growth, relief_rate=relief_rate)
    return df.iloc[0]


def test_lisa_bonus_is_capped_at_1000():
    # £100 a week is £5,200 a year, but a LISA takes £4,000 at most.
    row = first_year(100)
    assert row["LISA Value"] == pytest.approx(5_000)


def test_lisa_below_the_cap_gets_25_percent():
    row = first_year(50)
    assert row["LISA Value"] == pytest.approx(2_600 * 1.25)


def test_pension_relief_at_basic_rate():
    # Relief at source: £4,000 paid at 20% relief becomes £5,000.
    row = first_year(WEEKLY_4000, relief_rate=0.20)
    assert row["Pension Value"] == pytest.approx(5_000)


def test_pension_relief_at_higher_rate():
    row = first_year(WEEKLY_4000, relief_rate=0.40)
    assert row["Pension Value"] == pytest.approx(4_000 / 0.6)


def test_pension_counts_payments_above_the_lisa_cap():
    row = first_year(100, relief_rate=0.20)
    assert row["Pension Value"] == pytest.approx(5_200 / 0.8)


def test_pension_grows_at_4_percent_by_default():
    default = run_savings_projection(26, WEEKLY_4000, 0.07, 0.20)
    explicit = run_savings_projection(26, WEEKLY_4000, 0.07, 0.20,
                                      pension_growth_rate=0.04)
    assert default.equals(explicit)


def test_each_account_uses_its_own_growth_rate():
    # Second birthday: LISA (5,000 x 1.07 + 5,000) x 0.99, pension 5,000 x 1.04 + 5,000.
    df = run_savings_projection(26, WEEKLY_4000, 0.07, 0.20, pension_growth_rate=0.04)
    assert df["LISA Value"].iloc[1] == pytest.approx(10_246.50)
    assert df["Pension Value"].iloc[1] == pytest.approx(10_200)


def test_same_rates_leave_only_the_fee_between_them():
    df = run_savings_projection(26, WEEKLY_4000, 0.04, 0.20, pension_growth_rate=0.04)
    assert df["LISA Value"].iloc[0] == pytest.approx(df["Pension Value"].iloc[0])
    assert df["LISA Value"].iloc[-1] < df["Pension Value"].iloc[-1]


def test_projection_runs_to_60():
    df = run_savings_projection(26, WEEKLY_4000, 0.05, 0.20)
    assert df["Age"].iloc[0] == 26
    assert df["Age"].iloc[-1] == 60
