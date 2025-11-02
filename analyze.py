from pathlib import Path
from datetime import date, datetime
import pandas as pd
import matplotlib.pyplot as plt

CSV_PATH = Path("employees.csv")
OUT = Path("charts")
OUT.mkdir(parents=True, exist_ok=True)

def age_from_iso(s: str) -> int:
    b = datetime.fromisoformat(s).date()
    t = date.today()
    return t.year - b.year - ((t.month, t.day) < (b.month, b.day))

def age_bucket(age: int) -> str:
    if age < 18:
        return "younger_18"
    if age < 45:
        return "18-45"
    if age < 70:
        return "45-70"
    return "older_70"


def safe_bar(labels, values, title, filename):
    plt.figure()
    plt.bar(labels, values)
    plt.title(title)
    plt.ylabel("Кількість")
    plt.tight_layout()
    plt.savefig(OUT / filename)
    plt.close()

def main():
    try:
        df = pd.read_csv(CSV_PATH, encoding="utf-8")
    except Exception as e:
        print("Проблема з CSV:", e)
        return

    print("Ok")

    df["Вік"] = df["Дата народження"].apply(age_from_iso)
    df["Категорія віку"] = df["Вік"].apply(age_bucket)

    by_gender = df["Стать"].value_counts().sort_index()
    print("\nКількість за статтю:")
    for k, v in by_gender.items():
        print(f"{k}: {v}")
    safe_bar(list(by_gender.index), list(by_gender.values),
             "За статтю", "gender_counts.png")

    by_bucket = df["Категорія віку"].value_counts().reindex(
        ["younger_18","18-45","45-70","older_70"], fill_value=0
    )
    print("\nКількість за віковими категоріями:")
    for k, v in by_bucket.items():
        print(f"{k}: {v}")
    safe_bar(list(by_bucket.index), list(by_bucket.values),
             "За віком", "age_counts.png")
    
    cross = pd.crosstab(df["Категорія віку"], df["Стать"]).reindex(
        ["younger_18","18-45","45-70","older_70"]
    ).fillna(0).astype(int)

    print("\nСтать у кожній віковій категорії:")
    for row in cross.itertuples():
        label = row.Index
        vals = row[1:]
        cols = list(cross.columns)
        pairs = ", ".join(f"{c}: {v}" for c, v in zip(cols, vals))
        print(f"{label} -> {pairs}")

    for bucket in cross.index:
        labels = list(cross.columns)
        values = list(cross.loc[bucket].values)
        safe_bar(labels, values,
                 f"Стать у категорії {bucket}",
                 f"gender_in_{bucket}.png")

    print(f"\nГрафіки збережені у {OUT.resolve()}")

if __name__ == "__main__":
    main()