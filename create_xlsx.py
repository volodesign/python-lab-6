from pathlib import Path
from datetime import date
import pandas as pd


CSV_PATH = Path("employees.csv")
XLSX_PATH = Path("processed.xlsx")

def calc_age(birth: str) -> int:
    b = date.fromisoformat(birth)
    today = date.today()
    return today.year - b.year - ((today.month, today.day) < (b.month, b.day))

def to_short(df: pd.DataFrame) -> pd.DataFrame:
    out = df.copy()
    out["Вік"] = out["Дата народження"].apply(calc_age)
    out = out[["Прізвище","Ім’я","По батькові","Дата народження","Вік"]]
    out.insert(0, "№", range(1, len(out) + 1))
    return out

def main():
    try:
        df = pd.read_csv(CSV_PATH, encoding="utf-8")
    except Exception as e:
        print("Проблема з CSV:", e)
        return

    try:
        XLSX_PATH.parent.mkdir(parents=True, exist_ok=True)
        with pd.ExcelWriter(XLSX_PATH, engine="openpyxl") as xw:

            df.to_excel(xw, index=False, sheet_name="all")

            tmp = df.copy()
            tmp["Вік"] = tmp["Дата народження"].apply(calc_age)

            you18 = tmp[tmp["Вік"] < 18]
            age18_45 = tmp[(tmp["Вік"] >= 18) & (tmp["Вік"] < 45)]
            age45_70 = tmp[(tmp["Вік"] >= 45) & (tmp["Вік"] < 70)]
            old70 = tmp[tmp["Вік"] >= 70]

            to_short(you18).to_excel(xw, index=False, sheet_name="younger_18")
            to_short(age18_45).to_excel(xw, index=False, sheet_name="18-45")
            to_short(age45_70).to_excel(xw, index=False, sheet_name="45-70")
            to_short(old70).to_excel(xw, index=False, sheet_name="older_70")

        print("Ok")
    except Exception as e:
        print("Не вдалося створити XLSX:", e)

if __name__ == "__main__":
    main()