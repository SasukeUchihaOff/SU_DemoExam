import pandas as pd  # pip install pandas openpyxl

excel_file = r"Задание ДЭ 09_02_07 2027/Прил_2_ОЗ_КИМ_09.02.07-2-2027/tables.xlsx"

for sheet_name, df in pd.read_excel(excel_file, sheet_name=None).items():
    df.to_csv(f"{sheet_name}.csv", index=False, encoding="utf-8-sig")
