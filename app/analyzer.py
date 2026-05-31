"""
Модуль финансового анализа.
Рассчитывает коэффициенты и присваивает кредитный рейтинг.
"""

from app.models import FinancialData, FinancialRatios, CreditRatingResponse


def calculate_ratios(data: FinancialData) -> FinancialRatios:
    """
    Рассчитывает финансовые коэффициенты на основе входных данных.

    ROS (Рентабельность продаж): net_profit / revenue
    Ликвидность (упрощенно): total_assets / total_liabilities
    Финансовая независимость: equity / total_assets
    Долговая нагрузка: total_liabilities / equity
    """
    ros = data.net_profit / data.revenue if data.revenue > 0 else 0.0
    liquidity = data.total_assets / data.total_liabilities if data.total_liabilities > 0 else float('inf')
    independence = data.equity / data.total_assets if data.total_assets > 0 else 0.0
    debt_to_equity = data.total_liabilities / data.equity if data.equity > 0 else float('inf')

    return FinancialRatios(
        profitability_ratio=round(ros, 4),
        current_liquidity_ratio=round(liquidity, 4),
        financial_independence_ratio=round(independence, 4),
        debt_to_equity_ratio=round(debt_to_equity, 4)
    )


def assign_rating(ratios: FinancialRatios) -> tuple[str, str, str]:
    """
    Определяет кредитный рейтинг и уровень риска.

    Критерии (учебные, упрощенные):
    - Рейтинг A (Низкий риск): Рентабельность > 0.15, Ликвидность > 1.5, Независимость > 0.5
    - Рейтинг B (Умеренный риск): Рентабельность > 0.05, Ликвидность > 1.0, Независимость > 0.3
    - Рейтинг C (Высокий риск): хотя бы один из показателей ниже порога
    - Рейтинг D (Критический риск): отрицательная прибыль ИЛИ долг превышает активы ИЛИ капитал ≤ 0
    """
    # Проверка на критический риск
    if (ratios.profitability_ratio <= 0 or
            ratios.current_liquidity_ratio < 1.0 or
            ratios.financial_independence_ratio <= 0):
        return ("D", "Кредитование не рекомендуется: высокий риск дефолта", "Критический")

    # Рейтинг A
    if (ratios.profitability_ratio > 0.15 and
            ratios.current_liquidity_ratio > 1.5 and
            ratios.financial_independence_ratio > 0.5):
        return ("A", "Рекомендуется выдача кредита на льготных условиях", "Низкий")

    # Рейтинг B
    if (ratios.profitability_ratio > 0.05 and
            ratios.current_liquidity_ratio > 1.0 and
            ratios.financial_independence_ratio > 0.3):
        return ("B", "Кредит возможен со стандартным мониторингом", "Средний")

    # Рейтинг C
    return ("C", "Требуется дополнительный залог или поручительство", "Высокий")


def analyze_company(data: FinancialData) -> CreditRatingResponse:
    """
    Главная функция анализа: расчет коэффициентов + присвоение рейтинга.
    """
    ratios = calculate_ratios(data)
    rating, recommendation, risk_level = assign_rating(ratios)

    return CreditRatingResponse(
        company_name=data.company_name,
        ratios=ratios,
        rating=rating,
        recommendation=recommendation,
        risk_level=risk_level
    )