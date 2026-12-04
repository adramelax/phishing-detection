# Обнаружение фишинговых сайтов по признакам URL

Проект по курсу «Основы ИИ в кибербезопасности».

## Что делает проект
Система классифицирует сайты как фишинговые или легитимные по 30 признакам URL/страницы (датасет Phishing Websites, UCI / OpenML id 4534). Сравниваются классический ML (Random Forest), нейросеть (MLP) и детектор аномалий (Isolation Forest), анализируется объяснимость (SHAP, feature importance) и устойчивость к подделке признаков (симуляция evasion-атаки на данных).

## Разметка классов
В ноутбуке целевая переменная: `1` — фишинг, `0` — легитимный сайт (в исходных данных UCI: `-1` — фишинг, `1` — легитимный). Признаки принимают значения -1 / 0 / 1.

## Структура
- `phishing_detection.ipynb` — весь пайплайн: данные → EDA → baseline → модели → метрики → ошибки → SHAP → adversarial-тест → демо
- `results/` — создаётся при запуске: `metrics.csv`, графики (PNG), обученные модели (`.joblib`)
- `report.docx` / `report.pdf` — итоговый отчёт (10 страниц)
- `README.md` — этот файл

## Запуск
Python 3.10+ (Jupyter, VS Code или Google Colab).
```bash
pip install scikit-learn pandas matplotlib seaborn shap jupyter
jupyter notebook phishing_detection.ipynb
```
Датасет скачивается автоматически через `sklearn.datasets.fetch_openml`.

## Результаты
Данные: 11055 записей, после удаления 5206 дубликатов 5849 (3019 фишинг, 2830 легитимные). Тест: 25%, стратификация, random_state = 42.

| Модель | ROC-AUC | Accuracy | Precision | Recall | F1 |
|---|---|---|---|---|---|
| LogReg (baseline) | 0.9757 | 0.9118 | 0.9207 | 0.9073 | 0.9139 |
| Decision Tree (baseline) | 0.9736 | 0.9091 | 0.9587 | 0.8609 | 0.9072 |
| **Random Forest** | **0.9854** | **0.9412** | **0.9601** | **0.9245** | **0.9420** |
| MLP | 0.9743 | 0.9228 | 0.9280 | 0.9219 | 0.9249 |
| Isolation Forest | 0.6686 | 0.5721 | 0.7247 | 0.2755 | 0.3992 |

Ключевые признаки (SHAP и feature importance): SSLfinal_State, URL_of_Anchor, having_Sub_Domain, Prefix_Suffix, web_traffic. Подделка двух главных признаков (feature-level evasion simulation) снижает recall Random Forest с 0.925 до 0.115. Подробности в `report.pdf`.

## Безопасность
Используется только открытый датасет. Атаки на признаки — симуляция на данных, реальные системы не затрагиваются.

## Вклад участников
| Участник | Роли | Вклад |
|---|---|---|
| Нурлазатов Ерасыл | Data engineer, ML engineer, XAI analyst, Security analyst | 100%: данные, модели, оценка, объяснимость, отчёт |
