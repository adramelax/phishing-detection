"""Демо: проверка сайта по 30 признакам (-1 / 0 / 1) с объяснением решения.

Запуск:
    python demo.py                       # три примера
    python demo.py '{"SSLfinal_State": -1, "URL_of_Anchor": -1}'   # свой набор (остальные = 0)
Нужны файлы results/model_rf.joblib и results/model_rf_adv.joblib из ноутбука.
"""
import sys, json, warnings
warnings.filterwarnings("ignore")
import joblib, numpy as np, pandas as pd

MODELS = {"RF": "results/model_rf.joblib", "RF + adv. training": "results/model_rf_adv.joblib"}


def explain(model, row, k=3):
    """Топ-k признаков, повлиявших на решение (SHAP; если shap нет, то замена признака на 'легитимное' 1)."""
    try:
        import shap
        sv = shap.TreeExplainer(model).shap_values(row)
        sv = sv[1] if isinstance(sv, list) else (sv[:, :, 1] if getattr(sv, "ndim", 2) == 3 else sv)
        contrib = pd.Series(sv[0], index=row.columns)
    except ImportError:
        base = model.predict_proba(row)[0, 1]
        contrib = pd.Series({c: base - model.predict_proba(row.assign(**{c: 1}))[0, 1] for c in row.columns})
    return contrib.reindex(contrib.abs().sort_values(ascending=False).index).head(k)


def check_website_features(features, model, threshold=0.5):
    cols = list(model.feature_names_in_)
    row = pd.DataFrame([{c: features.get(c, 0) for c in cols}])[cols]
    p = float(model.predict_proba(row)[0, 1])
    return {"вердикт": "ФИШИНГ" if p >= threshold else "легитимный", "P(фишинг)": round(p, 3),
            "почему": {f: (int(row[f].iloc[0]), round(float(v), 3)) for f, v in explain(model, row).items()}}


if __name__ == "__main__":
    models = {n: joblib.load(p) for n, p in MODELS.items()}
    cols = list(models["RF"].feature_names_in_)
    if len(sys.argv) > 1:
        examples = {"ваш пример": json.loads(sys.argv[1])}
    else:
        examples = {
            "типичный легитимный сайт (все признаки = 1)": {c: 1 for c in cols},
            "явный фишинг (все признаки = -1)": {c: -1 for c in cols},
            "атака: ключевые признаки подделаны под 'легитимные'": {**{c: -1 for c in cols},
                "SSLfinal_State": 1, "URL_of_Anchor": 1},
        }
    for title, feats in examples.items():
        print("\n==", title)
        for name, m in models.items():
            r = check_website_features(feats, m)
            print(f"  [{name}] {r['вердикт']}  P={r['P(фишинг)']}")
            for f, (val, sv) in r["почему"].items():
                print(f"      {f} = {val:+d}  ->  вклад {sv:+.3f} (плюс = в сторону фишинга)")
