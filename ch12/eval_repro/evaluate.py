"""Same model, two ways to evaluate it.

A screening task where 1 case in 100 is positive (like an early cancer flag).
A model that always says 'negative' scores 99% accuracy and finds no one.
Run: python evaluate.py
"""
import json
from sklearn.datasets import make_classification
from sklearn.dummy import DummyClassifier
from sklearn.linear_model import LogisticRegression
from sklearn.metrics import accuracy_score, precision_score, recall_score
from sklearn.model_selection import train_test_split

SEED = 42  # fixed, so a colleague gets the same numbers

X, y = make_classification(n_samples=20000, n_features=20, n_informative=5,
                           weights=[0.99], flip_y=0, class_sep=1.5,
                           random_state=SEED)
X_tr, X_te, y_tr, y_te = train_test_split(X, y, test_size=0.3,
                                          stratify=y, random_state=SEED)

models = {
    "always_negative": DummyClassifier(strategy="most_frequent"),
    "logistic_balanced": LogisticRegression(class_weight="balanced", max_iter=1000),
}
results = {}
for name, model in models.items():
    pred = model.fit(X_tr, y_tr).predict(X_te)
    results[name] = {
        "accuracy": round(accuracy_score(y_te, pred), 4),
        "recall": round(recall_score(y_te, pred), 4),
        "precision": round(precision_score(y_te, pred, zero_division=0), 4),
    }
    r = results[name]
    print(f"{name:18} accuracy={r['accuracy']:.3f}  recall={r['recall']:.3f}  precision={r['precision']:.3f}")

with open("results.json", "w") as f:
    json.dump(results, f, indent=2, sort_keys=True)
