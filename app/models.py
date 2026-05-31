"""
Модели данных для FinTech Analyzer.
Входные данные — финансовая информация о компании.
Выходные — коэффициенты и решение.
"""

from pydantic import BaseModel, Field, field_validator
from typing import Optional


class FinancialData(BaseModel):
    """
    Входные данные для анализа компании.
    Все суммы указываются в тысячах рублей.
    """
    company_name: str = Field(..., description="Название компании", example="ООО Синергия Тех")
    revenue: float = Field(..., gt=0, description="Выручка (тыс. руб)", example=50000.0)
    net_profit: float = Field(..., description="Чистая прибыль (тыс. руб)", example=10000.0)
    total_assets: float = Field(..., gt=0, description="Активы (тыс. руб)", example=200000.0)
    total_liabilities: float = Field(..., ge=0, description="Обязательства (тыс. руб)", example=80000.0)
    equity: Optional[float] = Field(None, description="Собственный капитал (тыс. руб)")

    @field_validator("equity", mode="before")
    @classmethod
    def validate_equity(cls, v, info):
        """Если собственный капитал не передан — вычисляем как Активы - Обязательства."""
        if v is None:
            values = info.data
            return values.get("total_assets", 0) - values.get("total_liabilities", 0)
        return v


class FinancialRatios(BaseModel):
    """Финансовые коэффициенты"""
    profitability_ratio: float = Field(..., description="Рентабельность продаж (ROS) = Чистая прибыль / Выручка")
    current_liquidity_ratio: float = Field(..., description="Коэффициент текущей ликвидности (условно = Активы / Обязательства)")
    financial_independence_ratio: float = Field(..., description="Коэффициент финансовой независимости = Собственный капитал / Активы")
    debt_to_equity_ratio: float = Field(..., description="Отношение долга к собственному капиталу = Обязательства / Капитал")


class CreditRatingResponse(BaseModel):
    """Итоговый ответ системы"""
    company_name: str
    ratios: FinancialRatios
    rating: str  # A, B, C, D
    recommendation: str
    risk_level: str  # Низкий, Средний, Высокий, Критический