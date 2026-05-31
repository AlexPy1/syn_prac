"""
FinTech Analyzer — микросервис для финансового анализа контрагентов.
Автор: Студент Университета «Синергия»
"""

from fastapi import FastAPI, HTTPException
from app.models import FinancialData, CreditRatingResponse
from app.analyzer import analyze_company

# Создание приложения
app = FastAPI(
    title="Синергия FinTech Analyzer",
    description="Учебный проект: анализ финансового состояния компании и расчет кредитного рейтинга",
    version="1.0.0"
)


@app.get("/")
def root():
    """Корневой эндпоинт — приветствие"""
    return {
        "message": "Добро пожаловать в Синергия FinTech Analyzer",
        "docs": "/docs",
        "endpoints": ["POST /analyze"]
    }


@app.post("/analyze", response_model=CreditRatingResponse)
def analyze(data: FinancialData):
    """
    Анализ компании на основе финансовых показателей.

    - **company_name**: Название компании
    - **revenue**: Выручка (тыс. руб)
    - **net_profit**: Чистая прибыль (тыс. руб)
    - **total_assets**: Активы (тыс. руб)
    - **total_liabilities**: Обязательства (тыс. руб)
    - **equity**: (опционально) Собственный капитал, если не указан, вычисляется автоматически

    Возвращает кредитный рейтинг (A/B/C/D) и рекомендацию.
    """
    try:
        result = analyze_company(data)
        return result
    except Exception as e:
        raise HTTPException(status_code=400, detail=f"Ошибка анализа: {str(e)}")


# Точка входа для запуска сервера (если файл запущен напрямую)
if __name__ == "__main__":
    import uvicorn

    uvicorn.run(app, host="0.0.0.0", port=8000, reload=True)