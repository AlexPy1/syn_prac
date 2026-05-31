"""
Модульное тестирование анализатора.
"""

import pytest
from app.models import FinancialData
from app.analyzer import calculate_ratios, assign_rating, analyze_company


def test_calculate_ratios():
    """Проверка расчета коэффициентов"""
    data = FinancialData(
        company_name="Тест",
        revenue=1000,
        net_profit=200,
        total_assets=5000,
        total_liabilities=2000,
        equity=3000
    )
    ratios = calculate_ratios(data)

    assert ratios.profitability_ratio == 0.2  # 200/1000
    assert ratios.current_liquidity_ratio == 2.5  # 5000/2000
    assert ratios.financial_independence_ratio == 0.6  # 3000/5000
    assert ratios.debt_to_equity_ratio == 0.6667  # 2000/3000


def test_assign_rating_a():
    """Рейтинг A: отличные показатели"""
    ratios = calculate_ratios(FinancialData(
        company_name="A-компания",
        revenue=1000, net_profit=200, total_assets=10000, total_liabilities=3000
    ))
    rating, rec, risk = assign_rating(ratios)
    assert rating == "A"
    assert risk == "Низкий"


def test_assign_rating_b():
    """Рейтинг B: средние показатели"""
    ratios = calculate_ratios(FinancialData(
        company_name="B-компания",
        revenue=1000, net_profit=80, total_assets=5000, total_liabilities=3500
    ))
    rating, rec, risk = assign_rating(ratios)
    assert rating == "B"
    assert risk == "Средний"


def test_assign_rating_c():
    """Рейтинг C: слабые показатели, но не критичные"""
    ratios = calculate_ratios(FinancialData(
        company_name="C-компания",
        revenue=1000, net_profit=30, total_assets=2000, total_liabilities=1600
    ))
    rating, rec, risk = assign_rating(ratios)
    assert rating == "C"
    assert risk == "Высокий"


def test_assign_rating_d_critical():
    """Рейтинг D: отрицательная прибыль"""
    ratios = calculate_ratios(FinancialData(
        company_name="D-компания",
        revenue=1000, net_profit=-50, total_assets=5000, total_liabilities=3000
    ))
    rating, rec, risk = assign_rating(ratios)
    assert rating == "D"
    assert risk == "Критический"


def test_analyze_integration():
    """Интеграционный тест: полный цикл анализа"""
    result = analyze_company(FinancialData(
        company_name="Синергия Тест",
        revenue=50000,
        net_profit=12000,
        total_assets=250000,
        total_liabilities=75000
    ))
    assert result.company_name == "Синергия Тест"
    assert result.rating in ["A", "B", "C", "D"]
    assert result.ratings.profitability_ratio == 0.24