# Обнаружение фишинговых сайтов по признакам URL

Индивидуальный проект по курсу «Основы ИИ в кибербезопасности».

Датасет: **Phishing Websites** (UCI / OpenML id 4534), 30 признаков со значениями −1 / 0 / 1. Все evasion-тесты — искусственная симуляция на табличных данных; реальные сайты и системы не затрагиваются.

## Состав репозитория

- `phishing_detection.ipynb` — очистка данных, EDA, baseline, Random Forest, MLP, Isolation Forest, метрики, анализ ошибок, feature importance, SHAP, evasion и adversarial training.
- `demo.py` — демо двух сохранённых моделей: Random Forest и Random Forest с adversarial training.
- `results/metrics.csv` — метрики пяти моделей на тестовой выборке.
- `results/isolation_forest_sensitivity.csv` — чувствительность Isolation Forest к `contamination`.
- `results/*.png` — графики EDA, матрицы ошибок, feature importance, SHAP и устойчивости.
- `results/adversarial_training_1_7.csv` — создаётся дополнительной ячейкой 8.1 после её выполнения; в приложенном состоянии результат этой ячейки ещё не подтверждён.
- `results/model_*.joblib` — создаются при запуске ноутбука и не хранятся в GitHub (исключены через `.gitignore`).

## Запуск

```bash
pip install scikit-learn pandas numpy matplotlib seaborn shap joblib
jupyter notebook phishing_detection.ipynb
```

Выполните ячейки сверху вниз. Датасет загружается из OpenML, поэтому нужен интернет. Модели сохраняются в `results/`.

Для запуска демо после выполнения ноутбука:

```bash
python demo.py
python demo.py '{"SSLfinal_State": -1, "URL_of_Anchor": -1}'
```

Для демо нужны `results/model_rf.joblib` и `results/model_rf_adv.joblib`, созданные ноутбуком.

## Результаты на тестовой выборке (1 463 записи)

| Модель | Precision | Recall | F1 | ROC-AUC |
|---|---:|---:|---:|---:|
| Logistic Regression | 0.921 | 0.907 | 0.914 | 0.976 |
| Decision Tree | 0.959 | 0.861 | 0.907 | 0.974 |
| **Random Forest** | **0.960** | **0.925** | **0.942** | **0.985** |
| MLP | 0.928 | 0.922 | 0.925 | 0.974 |
| Isolation Forest | 0.725 | 0.276 | 0.399 | 0.669 |

Random Forest показал лучший F1. Подделка двух наиболее важных признаков снижает recall Random Forest до 0.115. Adversarial training, обученный на сценариях с 1–3 подделанными признаками, повышает recall на этих сценариях, но снижает precision на чистых данных до 0.844. При четырёх и более подделанных признаках recall в проверенном сценарии снова равен нулю.

## Ограничения

Модель работает с уже извлечёнными признаками, а не с произвольным URL. Evasion — искусственная модификация признаков, а не воспроизведение реальной атаки. Дополнительная ячейка 8.1 проверяет отдельный вариант adversarial training на 1–7 признаках; до фактического запуска её результаты не считаются подтверждёнными.
