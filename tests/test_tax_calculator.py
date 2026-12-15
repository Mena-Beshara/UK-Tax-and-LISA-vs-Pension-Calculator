import pytest

from uk_tax_savings.tax_calculator import (
    calculate_tax_and_ni, marginal_tax_rate, pension_relief_rate,
)


# Income tax worked out by hand from the 2025/26 bands (England and NI):
# basic-rate band £37,700 of taxable income, higher rate up to £125,140,
# allowance tapering by £1 for every £2 over £100,000.
@pytest.mark.parametrize("income, expected_tax", [
    (10_000, 0),
    (30_000, 3_486),
    (60_000, 11_432),
    (110_000, 33_432),   # allowance £7,570; the band stays £37,700
    (125_140, 42_516),   # allowance gone
    (150_000, 53_703),   # additional rate on £24,860
])
def test_income_tax(income, expected_tax):
    assert calculate_tax_and_ni(income)["tax"] == pytest.approx(expected_tax)


@pytest.mark.parametrize("income, expected_ni", [
    (10_000, 0),
    (30_000, 1_394.40),   # 8% of £17,430
    (60_000, 3_210.60),   # 8% of £37,700, then 2% of £9,730
])
def test_national_insurance(income, expected_ni):
    result = calculate_tax_and_ni(income)
    assert result["national_insurance"] == pytest.approx(expected_ni)


def test_take_home_adds_up():
    r = calculate_tax_and_ni(45_000)
    assert r["income_after_tax"] + r["tax"] + r["national_insurance"] == pytest.approx(45_000)


@pytest.mark.parametrize("income, rate", [
    (10_000, 0.0), (30_000, 0.20), (60_000, 0.40), (110_000, 0.40), (150_000, 0.45),
])
def test_marginal_tax_rate(income, rate):
    assert marginal_tax_rate(income) == rate


def test_pension_relief_is_at_least_basic_rate():
    assert pension_relief_rate(10_000) == 0.20
    assert pension_relief_rate(30_000) == 0.20
    assert pension_relief_rate(60_000) == 0.40
